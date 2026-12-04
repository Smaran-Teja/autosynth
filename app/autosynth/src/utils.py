import ast
import inspect
import textwrap
import types
from dataclasses import dataclass

# Names of the autosynth decorators; these are stripped from any source shown to the model.
AUTOSYNTH_DECORATORS = {"synth", "synthdepend", "group", "specifies"}

_MISSING = object()


# ---------------------------------------------------------------------------
# Per-object metadata
#
# autosynth stores its bookkeeping (specs, dependencies, retry count, the query
# conversation, ...) as dunder attributes on the user's function/class. Reading
# them with hasattr/getattr is wrong for classes: a subclass would see (and
# mutate) its parent's attributes through inheritance. These helpers only look
# at the object's *own* attributes.
# ---------------------------------------------------------------------------

def own_attr(obj, name, default=None):
    '''
    Returns the attribute `name` set directly on obj (not inherited), or default.
    '''
    value = getattr(obj, "__dict__", {}).get(name, _MISSING)
    return default if value is _MISSING else value


def has_own_attr(obj, name) -> bool:
    return name in getattr(obj, "__dict__", {})


def own_list(obj, name) -> list:
    '''
    Returns obj's own list attribute `name`, creating an empty one on obj if needed.
    '''
    if not has_own_attr(obj, name):
        setattr(obj, name, [])
    return getattr(obj, "__dict__")[name]


def is_synth_target(obj) -> bool:
    '''
    If obj itself (not a parent class) was marked with @synth.
    '''
    return own_attr(obj, "__to_synthesize__", False) is True


# ---------------------------------------------------------------------------
# Dependencies
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ModuleDep:
    '''A module dependency, e.g. `import matplotlib.pyplot as plt`.'''
    module: types.ModuleType
    alias: str

    def import_line(self) -> str:
        if self.alias == self.module.__name__:
            return f"import {self.module.__name__}"
        return f"import {self.module.__name__} as {self.alias}"


@dataclass(frozen=True)
class ImportDep:
    '''An object imported from another module, e.g. `from datetime import timedelta`.'''
    module_name: str
    obj: object
    alias: str

    def import_line(self) -> str:
        name = self.obj.__name__
        if self.alias == name:
            return f"from {self.module_name} import {name}"
        return f"from {self.module_name} import {name} as {self.alias}"


def find_name_in_env(dep, env: dict):
    '''
    Returns the name that dep is bound to in env (e.g. "plt" for matplotlib.pyplot), or None.
    '''
    for name, obj in env.items():
        if obj is dep:
            return name
    return None


# ---------------------------------------------------------------------------
# Source code shown to the model
# ---------------------------------------------------------------------------

def _decorator_name(node: ast.expr):
    if isinstance(node, ast.Call):
        node = node.func
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):  # e.g. @autosynth.synth()
        return node.attr
    return None


def remove_decorators(code: str) -> str:
    '''
    Removes autosynth decorators (@synth, @synthdepend, @group, @specifies) from a
    piece of Python source, including decorators that span multiple lines.
    Other decorators (e.g. @dataclass, @given) are kept.
    '''
    dedented = textwrap.dedent(code)
    try:
        tree = ast.parse(dedented)
    except SyntaxError:
        # Not parseable on its own; fall back to dropping single-line decorators.
        lines = code.splitlines(keepends=True)
        lines = [l for l in lines if _decorator_name_from_line(l) not in AUTOSYNTH_DECORATORS]
        return ''.join(lines)

    drop = set()
    for node in ast.walk(tree):
        for dec in getattr(node, "decorator_list", []):
            if _decorator_name(dec) in AUTOSYNTH_DECORATORS:
                drop.update(range(dec.lineno, dec.end_lineno + 1))

    lines = dedented.splitlines(keepends=True)
    return ''.join(line for i, line in enumerate(lines, start=1) if i not in drop)


def _decorator_name_from_line(line: str):
    stripped = line.strip()
    if not stripped.startswith("@"):
        return None
    name = stripped[1:].split("(")[0].strip()
    return name.split(".")[-1]


def object_source(obj) -> str:
    '''
    Source of a user-written object with autosynth decorators removed.
    '''
    return remove_decorators(inspect.getsource(obj))


def dependent_source(dep) -> str:
    '''
    Source to show the model for a dependency: the synthesized code if it was synthesized,
    otherwise its source as written.
    '''
    synth_source = own_attr(dep, "__synth_source__")
    if synth_source is not None:
        return synth_source
    return object_source(dep)


def stringify_dependents(dependents) -> str:
    str_dependents = "You know about the following existing code:\n"

    module_deps_warning = "\nAssume that your code will be inserted into a file with the following lines of imports at the top of the file. You may use any of these imports if needed." \
            + " In your code, YOU SHOULD NOT RE-IMPORT THESE MODULES. You also STRICTLY MUST NOT import/use ANY other modules than the ones we tell you about."\
            + " Use the module(s) exactly as they are imported and with the same name, or else your code WILL FAIL. These are the existing imports at the top of the file: \n\n"

    module_deps = ""

    for dep in dependents:
        if isinstance(dep, (ModuleDep, ImportDep)):
            module_deps += dep.import_line() + "\n"
        else:
            # user-defined function or class
            str_dependents += "```python\n" + dependent_source(dep) + "\n```\n"

    if module_deps != "":
        str_dependents += f"{module_deps_warning} ```python\n{module_deps}```\n\n"

    str_dependents += "Use these to complete the following:\n"
    return str_dependents
