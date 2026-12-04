import ast
import inspect
from typing import Any
from . import execute
from . import query
from . import response
from . import cache
from . import globals
from . import format_utils as format
from .utils import has_own_attr


def _function_of(member):
    '''
    The plain function behind a class member (method, classmethod, staticmethod or property getter), or None.
    '''
    if isinstance(member, (classmethod, staticmethod)):
        member = member.__func__
    elif isinstance(member, property):
        member = member.fget
    return member if inspect.isfunction(member) else None


def code_to_obj(object: object, code: str, environment: dict[str, Any]) -> object:
    '''
    Runs the generated code in environment and returns the object it defines, checking that it has the same
    shape as the stub and copying the stub's docstrings (which hold the doctests) onto it.
    '''
    synth_obj = execute.str_to_object(code, object.__name__, environment)

    if inspect.isclass(object) != inspect.isclass(synth_obj):
        expected = "a class" if inspect.isclass(object) else "a function"
        raise TypeError(f"{object.__name__} must be {expected}, but the code you returned defines {type(synth_obj).__name__} {object.__name__}")

    if inspect.isclass(object):
        for name, member in vars(object).items():
            stub_fn = _function_of(member)
            if stub_fn is None:
                continue
            if not hasattr(synth_obj, name):
                raise AttributeError(f"class {object.__name__} you returned is missing the method {name}")
            synth_fn = _function_of(vars(synth_obj).get(name))
            if synth_fn is not None and stub_fn.__doc__:
                synth_fn.__doc__ = stub_fn.__doc__

    # Doc string, name
    if object.__doc__:
        synth_obj.__doc__ = object.__doc__
    synth_obj.__name__ = object.__name__

    # Source code
    synth_obj.__synth_source__ = code

    return synth_obj


def process_valid_synth(object: object, synth_obj: object, code: str, caching: bool):
    '''
    Function is called when a proper, valid object is found
    '''
    format.pending_msg("\n\nSuccessfully validated object, done synthesizing")
    if caching:
        cache.store(cache.key(object), code)
        format.pending_msg("Cache preferences: caching valid response", end = "\n")
    else:
        format.pending_msg("Cache preferences: not caching response", end = "\n")


def queryllm(object: object) -> str:
    '''
    Asks the model for an implementation of object and returns the code in its response
    '''
    if not has_own_attr(object, "__query__"):
        object.__query__ = query.Query()
        object.__query__.initial(object)
    resp = object.__query__.run()

    format.gpt_retrieve(resp, globals.SHOW_GPT_CONTENT)

    code = response.extract(resp)
    format.gpt_code(code, globals.SHOW_GPT_CONTENT)

    return code


def process_cached(object, code, environment) -> object:
    '''
    Runs previously synthesized (and validated) cached code.
    '''
    synth_object = code_to_obj(object, code, environment)

    format.title_msg("[synth: Cache] " + object.__name__, end="\n")
    format.gpt_code(code, globals.SHOW_GPT_CONTENT)

    format.pending_msg("✓ (found cached response, not validating)")

    # no need to test, etc: it was done before caching
    return synth_object




class DisallowedImport(Exception):
    '''
    Custom error if llm code tries to sneak in an import.
    '''
    def __init__(self, names: list[ast.alias]):
        self.names = names
        imp_name = ", ".join(alias.asname or alias.name for alias in names)
        super().__init__(f"Disallowed import: Attempted to import {imp_name}, but imports aren't allowed; use only the modules you were told are already imported")

class RemoveImports(ast.NodeTransformer):
    def visit_Import(self, node):
        raise DisallowedImport(node.names)

    def visit_ImportFrom(self, node):
        raise DisallowedImport(node.names)

def sanitize(code: str):
    remover = RemoveImports()
    new_code = remover.visit(ast.parse(code))
    return ast.unparse(new_code)
