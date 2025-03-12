from dotenv import load_dotenv
load_dotenv()
import traceback

from . import format_utils as format


def synthPBT(object: object, synth_object:object) -> bool:
    '''
    Function to check if generated code passes all property based tests.

    This is called only when synth_func passes all doctests. Returns if all Property tests pass. 
    '''
    success = True
    failed = ""

    if (not hasattr(object, "__pbt_specs__")):
        format.warn_msg("No property tests given for " + synth_object.__name__)
        return True
    

    synth_object.__pbt_specs__ = object.__pbt_specs__
    for spec in synth_object.__pbt_specs__:  
        try: 
            spec() # literally just run it...
            format.pending_msg("Test ran successfully: " + spec.__name__)

        except Exception as e:
            success = False
            format.test_failure("Test failure: " + spec.__name__)
            error = traceback.format_exc(limit=0)
            format.test_failure(error) 
            object.__query__.failed_test(error)
            if(failed == ""): 
                failed = spec.__name__
            else: 
                failed = failed + ", " + spec.__name__        
        
            

    
    if (not success):
        format.test_failure("These property test(s) that you wrote failed: " + failed)
    
    else:
        format.pending_msg("\n✓ All property tests pass")

    return success
        


