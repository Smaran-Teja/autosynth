from typing import Any
from .synthUnittest import synthUnittest
from .synthDoctest import synthDoctest
from .synthPBT import synthPBT
import traceback
from . import cache
from . import format_utils as format
from . import globals
from .process import code_to_obj, process_cached, process_valid_synth, queryllm, sanitize
from .utils import own_attr


class NotSynthesized(Exception):
    '''
    Raised when an object could not be synthesized
    '''
    def __init__(self, name_of_obj="None", reason=None):
        self.name_of_obj = name_of_obj
        self.reason = reason
        message = f"NotSynthesized: No implementation of {name_of_obj} was successfully synthesized"
        if reason:
            message += f": {reason}"
        super().__init__(message)


def total_attempts(object: object) -> int:
    '''
    Number of attempts for this object: @synth(num_tries=...) if given, else BASE_NUM_ATTEMPTS from the config.
    '''
    num_tries = own_attr(object, "__num_tries__")
    return globals.BASE_NUM_ATTEMPTS if num_tries is None else num_tries


def uses_cache(object: object) -> bool:
    '''
    Whether to use the cache for this object: @synth(cache=...) if given, else CACHE_FLAG from the config.
    '''
    use_cache = own_attr(object, "__use_cache__")
    return globals.CACHE_FLAG if use_cache is None else use_cache


def synth_start_message(attempt: int, num_attempts: int,  name: str):
    '''
    produces the starting synthesis message: "[Synth: Doctests + PBT] ..."
    '''
    if attempt > 0:
        format.title_msg(f"\n\n\n[synth: Doctests + PBT] {name} (attempt {attempt+1}/{num_attempts})")
    else:
        format.title_msg(f"\n\n\n[synth: Doctests + PBT] {name}")


def restore_environment(environment: dict[str, Any], snapshot: dict[str, Any]):
    '''
    Undoes changes a failed attempt made to the module's globals (names its code defined or rebound).
    '''
    for name in list(environment):
        if name not in snapshot:
            del environment[name]
    for name, value in snapshot.items():
        if environment.get(name) is not value:
            environment[name] = value


def validate(object: object, environment: dict[str, Any]):
    '''
    Synthesizes object, binding the result in environment (the globals of the object's module).
    Returns the synthesized object, or False if no attempt passed all of the tests.
    '''
    caching = uses_cache(object)

    #Check cache
    if caching:
        cached_code = cache.lookup(cache.key(object))
        if cached_code is not None:
            format.title_msg("\n\nFound object in cache...")
            snapshot = dict(environment)
            try:
                synth_object = process_cached(object, cached_code, environment)
                environment[object.__name__] = synth_object
                return synth_object
            except Exception as e:
                restore_environment(environment, snapshot)
                format.warn_msg(f"Cached code for {object.__name__} no longer runs ({e!r}); synthesizing again")

    num_attempts = total_attempts(object)

    #Master for loop for testing all specifications
    for attempt in range(num_attempts):
        synth_start_message(attempt, num_attempts, object.__name__)

        # Errors from the API itself (credentials, credits, refusals) are not the generated code's fault: let them propagate
        response_code = queryllm(object)

        snapshot = dict(environment)
        try:
            code = sanitize(response_code)
            synth_object = code_to_obj(object, code, environment) # newly synthesized object, what we want to return

        except Exception as e:
            restore_environment(environment, snapshot)
            format.title_msg("𐄂 failed to run")
            format.test_failure(f"Error raised trying to run code: ")
            error = ''.join(traceback.format_exception_only(type(e), e))
            format.test_failure(error)
            object.__query__.failed_to_run(error)
            continue

        #Bind the object's name to the newly synthesized object for testing
        #This is undone if the tests don't pass
        environment[object.__name__] = synth_object

        format.title_msg("[synth: Validation] " + object.__name__, end="\n\n")
        format.title_msg("[synth: Doctests] " + object.__name__ + ": ")

        if (not synthDoctest(object, synth_object, environment)):
            format.test_failure("[synth: Doctests] " + object.__name__ + ": Didn't move to unittests, failed at doctests")
            restore_environment(environment, snapshot)
            continue

        format.pending_msg("", end="\n\n")
        format.title_msg("[synth: Unittests] " + synth_object.__name__ + ": ")

        #doctests pass
        if (not synthUnittest(object, synth_object)):
            format.test_failure("[synth: Unittests] " + object.__name__ + ": Didn't move to PBT, failed at unittests")
            restore_environment(environment, snapshot)
            continue

        #unittests pass
        format.pending_msg("", end="\n\n")
        format.title_msg("[synth: PBT] " + synth_object.__name__ + ": ")

        if(synthPBT(object, synth_object)): # condition when everything passes
            process_valid_synth(object, synth_object, code, caching)
            return synth_object

        else: # failing condition: PBT only
            format.test_failure(f"[synth: PBT] {synth_object.__name__}: property tests failed")
            restore_environment(environment, snapshot)
            continue

    #out of the loop (failing condition):
    format.test_failure(f"\n\n[synth: Validation] {object.__name__}: ABANDONING: couldn't synthesize in {num_attempts} attempts")
    return False
