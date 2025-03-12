import inspect

# QUESTIONS
# How to stringify object names that are passed in
# Are there any other types that we need to consider?

def dependent_source(dep):
    if hasattr(dep, "__synth_source__"):
        return dep.__synth_source__
    else:
        return inspect.getsource(dep)

def stringify_dependents(dependents):
    str_dependents = "You know about:\n"

    for index in range(len(dependents)):

        # checking if it's a class
        if type(dependents[index]) == type:
            str_dependents += "```python\n" + dependent_source(dependents[index]) + "\n```"
        # checking if its a module
        elif hasattr(dependents[index], "__class__") and dependents[index].__class__.__name__ == 'module':
            str_dependents += "The " + dependents[index].__name__ + " module."
        # checking if its other (a.k.a a function)
        else:
            str_dependents += "```python\n" + dependent_source(dependents[index]) + "\n```"
        str_dependents += "\n"

    str_dependents += "Use these to complete the following:"
    return str_dependents

# determines if the object belongs to a class or not, and if its part of a class then it returns the class information, otherwise it returns an empty string
def class_func_str(f):
    if hasattr(f, "__owner_class__"):
        return "This function belongs to this class: " + inspect.getsource(f.__owner_class__)
    else:
        return ""