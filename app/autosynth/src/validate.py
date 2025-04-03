from typing import Any
from dotenv import load_dotenv
load_dotenv()
from .synthUnittest import synthUnittest
from .synthDoctest import synthDoctest
from .synthPBT import synthPBT
import traceback
from . import cache
from . import format_utils as format
from . import globals
from .process import code_to_obj, process_cached, process_valid_synth, queryllm, sanitize
import ast  

class NotSynthesized(Exception):
    '''
    Custom error if no object was synthesized after max attempts were made
    '''
    def __init__(self, name_of_obj="None."):
        self.name_of_obj = name_of_obj
        super().__init__("NotSynthesized: No implementation of " + self.name_of_obj + " was sucessfully synthesized.")


def total_attempts(object: object) -> int:
    '''
    Originally existed for a more sophistacates logic for number of attempts, just returns object.__num_tries__ now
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

    object.__num_tries__ = globals.BASE_NUM_ATTEMPTS if globals.BASE_NUM_ATTEMPTS != None else 3
    
    if object.__num_tries__ == None:
        object.__num_tries__ = globals.BASE_NUM_ATTEMPTS
        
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

def validate(object: object, environment: dict[str, Any]): 
    '''
    Returns the new environment after (attempting to) synthesize object.
    '''
    
    #Check cache
    if cache.lookup(cache.key(object)) and object.__use_cache__ == True:
        format.title_msg("\n\nFound object in cache...")
        synth_object = process_cached(object, environment) 
        environment[object.__name__] = synth_object
        return synth_object


    num_attempts = total_attempts(object)

    #Master for loop for testing all specifications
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

            #reset environment
            environment[object.__name__] = object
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
            return synth_object
        
        else: # failing condition: PBT only
            format.test_failure(f"[synth: PBT] {synth_object.__name__}: property tests failed") 

            #reset environment
            environment[object.__name__] = object 
            continue

    #out of the loop (failing condition):      
    format.test_failure(f"\n\n[synth: Validation] {object.__name__}: ABANDONING: couldn't synthesize in {num_attempts} attempts")
    return False