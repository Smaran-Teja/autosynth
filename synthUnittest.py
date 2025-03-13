from doctest import DocTestFinder, DocTestRunner
from typing import Any, List
import unittest
from dotenv import load_dotenv
load_dotenv()
import traceback
import format_utils as format
from io import StringIO




def hasNoTests(results: str) -> bool:
    '''
    If provided results string indicates lack of unittests.
    '''

    return ("Ran 0 tests" in results)


def hasErrors(results: str) -> bool: 
    '''
    If provided results string indicates presence of errors.
    '''
    return ("FAILED" in results)    
        
 
def synthUnittest(object:object, synth_object:object) -> bool:    
    '''
    Validates synth_object code to see if it passes unittest specifications. 
    
    Returns if the unittests have passed.
    '''

    runnerResults : StringIO = StringIO()

    try: 
        if (not hasattr(object, "__unittest_specs__")):
            format.warn_msg("No unittests provided to validate, moving onto property tests")
            return True
        
        synth_object.__unittest_specs__ = object.__unittest_specs__

        for spec in synth_object.__unittest_specs__:  
            suite = unittest.TestLoader().loadTestsFromTestCase(spec)
            tests : list[unittest.TestCase] = suite._tests
            test_names = map(lambda x : f"\"{x._testMethodName}\"", tests)
            test_names_str = ", ".join(test_names)

            if (test_names_str != ""):
                format.pending_msg("Running tests in " + test_names_str + "...")


            unittest.TextTestRunner(stream=runnerResults).run(suite)
            #TODO: Printing tests that run successfully/that fail to show progress


    except Exception as e:

        format.test_failure("𐄂 failed validation")
        format.test_failure(f"Ran into the following error when trying to run unittests: \n\n{e}")
        object.__query__.failed_to_run(traceback.format_exception(type(e), e, e.__traceback__))
        return False


    #1) Case when there are no tests: 
    if(hasNoTests(runnerResults.getvalue())):
        format.warn_msg("No unittests provided to validate, moving onto property tests")
        return True


    #2)Condition where all tests pass
    if(not (hasErrors(runnerResults.getvalue()))):
        format.pending_msg("✓ All unittests pass, moving onto property tests now")
        return True
    
    
    #3)Case when there are some errors
    else: 
        format.test_failure("𐄂 failed validation: Unittest(s) failed")
        errors = runnerResults.getvalue()
        format.pending_msg("The following test(s) you wrote failed: ")
        format.test_failure(errors) 
        object.__query__.failed_test(errors)

        return False
            
