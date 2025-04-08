
import ast
from typing import Any
from . import execute
import inspect
from . import query
from . import response
from . import execute
from . import cache
from . import globals
from . import format_utils as format


def code_to_obj(object: object, code: str, environment: dict[str, Any]) -> object:
    '''
    Copies object attributes from original object to the output object.
    '''
    synth_obj = execute.str_to_object(code, object.__name__, environment)

    # Doc string, name
    synth_obj.__doc__ = object.__doc__
    synth_obj.__name__ = object.__name__

    # Doc strings of inner-methods (if synthesizing a class)
    if (inspect.isclass(object)):
        for method_name in dir(object):
            f_method = getattr(object, method_name)
            if callable(f_method) and (not method_name.startswith("__") or method_name == "__init__"):
                synth_method = getattr(synth_obj, method_name)
                synth_method.__doc__ = f_method.__doc__
                
    # Source code
    synth_obj.__synth_source__ = code

    return synth_obj



def process_valid_synth(object: object, synth_obj: object,  code: str):
    '''
    Function is called when a proper, valid object is found
    '''
    format.pending_msg("\n\nSuccessfully validated object, done synthesizing")
    if object.__use_cache__:
        cache.store(cache.key(object), code)
        format.pending_msg("Cache preferences: caching valid response", end = "\n")
    else:
        format.pending_msg("Cache preferences: not caching response", end = "\n")



def queryllm(object: object) -> str:
    '''
    Retrieves executable source code from model (even if already cached)
    '''
    if not hasattr(object, "__query__"):
        object.__query__ = query.Query()
        object.__query__.initial(object)
    resp = object.__query__.run()

    format.gpt_retrieve(resp, globals.SHOW_GPT_CONTENT)

    code = response.extract(resp)
    format.gpt_code(code, globals.SHOW_GPT_CONTENT)

    return sanitize(code)

def process_cached(object, environment) -> object: 
    '''
    To retrieve previously synthesized cached response.
    '''
    code = cache.lookup(cache.key(object))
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
        imp_name = ""
        for alias in names:
            if alias.asname:
                imp_name = alias.asname
            else:
                imp_name = alias.name
        super().__init__(f"Disallowed import: Attempted to import {imp_name}, but imports aren't allowed")

class RemoveImports(ast.NodeTransformer):
    def visit_Import(self, node):
        raise DisallowedImport(node.names)
            
        
    def visit_ImportFrom(self, node):
        raise DisallowedImport(node.names)
    
def sanitize(code: str):
    remover = RemoveImports()
    new_code = remover.visit(ast.parse(code))
    return ast.unparse(new_code)

