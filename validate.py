from typing import Any
from dotenv import load_dotenv
load_dotenv()
from synthUnittest import synthUnittest
from synthDoctest import synthDoctest
from synthPBT import synthPBT
from inspect import getsourcelines
import traceback
import cache
import query
import response
import execute
import format_utils as format
import globals
import inspect

class NotSynthesized(Exception):
    '''
    Custom error if no object was synthesized after max attempts were made
    '''
    def __init__(self, name_of_obj="None."):
        self.name_of_obj = name_of_obj
        super().__init__("NotSynthesized: No implementation of " + self.name_of_obj + " was sucessfully synthesized.")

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

    return code
    

def valid_dependencies(object, env) -> bool:
    '''
    Checks that all the dependencies that were supposed to be synthesized, 
    have been successfully synthesized.

    For use in layered synthesis, where dependents are also synthesized.
    '''
    for dep in object.__synth_dependents__:
        latest_dep = env[dep.__name__] #in synthdepend(...), we pass in the dependent object itself, not its name 
                                       #this line is to get the latest object with that name (since it changes after synthesis)
        if hasattr(latest_dep, "__to_synthesize__") and latest_dep.__to_synthesize__:
            return False
    return True


def process_cached(object, environment) -> object: 
    '''
    To retrieve previously synthesized cached response.
    '''
    code = cache.lookup(cache.key(object))
    synth_object = code_to_obj(object, code, environment)


    format.title_msg("[synth: Cache] " + object.__name__, end="\n")
    format.gpt_code(code, globals.SHOW_GPT_CONTENT)

    format.pending_msg("✓ (found cached response, not validating)")
    
    environment[object.__name__] = synth_object
    
    # no need to test, etc: it was done before caching
    return synth_object


def total_attempts(object: object) -> int:
    '''
    Increasing number of retries to 1 more than __num_tries__ for every class method, 
    to a max of 5 extra tries.

    Ignores first class method (a single method class is retried as many times as a single object)
    '''
    

    num_extra_tries = 0 

    for method_name in dir(object):
        method = getattr(object, method_name)
        if callable(method) and not method_name.startswith('__'):
            num_extra_tries += 0 # potentially change logic to something fancier, for now, got rid of adding extra for class methods
    
    if (num_extra_tries != 0):
        num_extra_tries = num_extra_tries - 1   # ignoring the first class method

    if (num_extra_tries > 5):
        num_extra_tries = 5 # capping to a max of 5 additional tries

    total_tries = object.__num_tries__ + num_extra_tries

    return total_tries # always same as initial __num_tries for now, maybe something fancier later.
    



def synth_start_message(attempt: int, num_attempts: int,  name: str):
    '''
    produces the starting synthesis message: "[Synth: Doctests + PBT] ..."
    '''
    if attempt > 0:
        format.title_msg(f"\n\n\n[synth: Doctests + PBT] {name} (attempt {attempt+1}/{num_attempts})")
    else:
        format.title_msg(f"\n\n\n[synth: Doctests + PBT] {name}")


def update_synth_deps(object: object, environment: dict[str: Any]):
    '''
    Updates provided synth deps of the object to latest in environment with same name
    '''
    cur_deps = object.__synth_dependents__
    new_deps = []
    for dep in cur_deps:
        if dep.__name__ in environment:
            new_deps.append(environment[dep.__name__])
        else:
            new_deps.append(dep)
    object.__synth_dependents__ = new_deps
    return object


def validate(object: object, environment: dict[str, Any]): 
    '''
    Returns the new environment after (attempting to) synthesize object.
    '''

    # check all dependencies that were tagged by synth have been synthesized
    if not valid_dependencies(object, environment):
        format.test_failure(f"[synth: Validation] {object.__name__}: Abandoning: unsynthesized dependency. ")
        return False
    
    #Check cache
    if cache.lookup(cache.key(object)) and object.__use_cache__ == True:
        format.title_msg("\n\nFound object in cache...")
        process_cached(object, environment)
        return environment

    #Checking if method is failing on the same method to not use all object's tries on one method
    initialTries = object.__num_tries__
    methodTries = 0
    failingTest = ""

    num_attempts = total_attempts(object)
    object = update_synth_deps(object, environment)

    #Master for loop for testing both doctests and property tests
    for attempt in range(num_attempts):
        synth_start_message(attempt, num_attempts, object.__name__)

        code = queryllm(object) # string of LLM response, executable code
        
        try:
            synth_object = code_to_obj(object, code, environment) # newly synthesized object, what we want to return 
        
        except Exception as e:
            format.title_msg("𐄂 failed to run")
            format.test_failure(f"Error raised trying to run code: ")
            format.test_failure(traceback.format_exception(type(e), e, e.__traceback__))
            object.__query__.failed_to_run(traceback.format_exception(type(e), e, e.__traceback__))
            continue

        #Initially setting the object name in scope to refer to newly synthesized object for testing
        #This will be changed back to original object if tests dont run successfully
        environment[object.__name__] = synth_object

        format.title_msg("[synth: Validation] " + object.__name__, end="\n\n")


        format.title_msg("[synth: Doctests] " + object.__name__ + ": ")


        if (not synthDoctest(object, synth_object, environment)):
            format.test_failure("[synth: Doctests] " + object.__name__ + ": Didn't move to unittests, failed at doctests")

            if(hasattr(synth_object, "_running_Test__") and 
               synth_object.__runningTest__ != None and 
               synth_object.__runningTest__ == failingTest):
                methodTries += 1
            else:
                methodTries = 1
                failingTest = synth_object.__runningTest__
            #reset environment
            environment[object.__name__] = object
            if(methodTries > initialTries * 2):
                format.test_failure(f"\n\n[synth: Validation] {object.__name__}: ABANDONING: couldn't synthesize {synth_object.__runningTest__.doctstring} in {initialTries} attempts")
                break
            continue

        format.pending_msg("", end="\n\n")
        format.title_msg("[synth: Unittests] " + synth_object.__name__ + ": ")

        #doctests pass
        if (not synthUnittest(object, synth_object)):
            format.test_failure("[synth: Unittests] " + object.__name__ + ": Didn't move to PBT, failed at unittests")

            #reset environment
            environment[object.__name__] = object

            continue



        #unittests pass
        format.pending_msg("", end="\n\n")
        format.title_msg("[synth: PBT] " + synth_object.__name__ + ": ")

        if(synthPBT(object, synth_object)): # condition when everything passes
            process_valid_synth(object, synth_object, code)
            return environment
        
        else: # failing condition: PBT only
            format.test_failure(f"[synth: PBT] {synth_object.__name__}: property tests failed") 

            #reset environment
            environment[object.__name__] = object 
            continue

    #out of the loop (failing condition):      
    format.test_failure(f"\n\n[synth: Validation] {object.__name__}: ABANDONING: couldn't synthesize in {num_attempts} attempts")
    return False