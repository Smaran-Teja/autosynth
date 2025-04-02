import inspect
import types

# QUESTIONS
# How to stringify object names that are passed in
# Are there any other types that we need to consider?

def dependent_source(dep):
    if hasattr(dep, "__synth_source__"):
        return dep.__synth_source__
    else:
        return inspect.getsource(dep)

def remove_decorators(code: str):
    lines = code.splitlines(keepends=True)
    lines = [line for line in lines if not line.startswith(("@synth", "@group", "@specifies"))]
    return ''.join(lines)

def stringify_dependents(dependents):
    str_dependents = "You know about the following existing code:\n"

    module_deps_warning = "\nAssume that your code will be inserted into a file with the following lines of imports at the top of the file. You may use any of these imports if needed." \
            + " In your code, YOU SHOULD NOT RE-IMPORT THESE MODULES. You also STRICTLY MUST NOT import/use ANY other modules than the ones we tell you about."\
            + " Use the module(s) exactly as they are imported and with the same name, or else your code WILL FAIL. These are the existing imports at the top of the file: \n\n"
    
    module_deps = ""

    for dep in dependents:
        # checking if it's a class
        if type(dep) == type:
            str_dependents += "```python\n" + dependent_source(dep) + "\n```"

        #checking if it's a module
        elif isinstance(dep, list) and len(dep) == 2 and isinstance(dep[0], types.ModuleType):
            if dep[1] == "":
                module_deps += f"import {dep.__name__}\n"
            else:
                module_deps += f"import {dep[0].__name__} as {dep[1]}\n"


        # checking if it's an imported function/class
        elif isinstance(dep, list) and len(dep) == 2 and isinstance(dep[0], str):
            if dep[0] != "":
                module_deps += f"from {dep[0]} import {dep[1].__name__}\n"
            else:
                module_deps += f"import {dep[1].__name__}\n"


        # user-defined function or class
        else:
            str_dependents += "```python\n" + dependent_source(dep) + "\n```"
        str_dependents += "\n"
    
    if (module_deps != ""):
        module_deps = f"{module_deps_warning} ```python\n{module_deps}\n```\n\n"
        str_dependents += module_deps
    

    str_dependents += "Use these to complete the following:\n"
    return remove_decorators(str_dependents)

# determines if the object belongs to a class or not, and if its part of a class then it returns the class information, otherwise it returns an empty string
def class_func_str(f):
    if hasattr(f, "__owner_class__"):
        return "This function belongs to this class: " + inspect.getsource(f.__owner_class__)
    else:
        return ""