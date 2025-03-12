from doctest import DocTestFinder, DocTestRunner
from typing import Any, List
from dotenv import load_dotenv
load_dotenv()
import traceback
from . import format_utils as format



def hasErrors(results: List[str]) -> bool: 
    '''
    If provided results string indicates presence of errors.
    '''
    for r in results: 
        if(r.startswith("**************")): 
            return True
    return False


def getErrors(results: List[str]) -> str: 
    #checking defensively for errors
    if (not hasErrors(results)):
        raise Exception("Tried to find errors, but no errors exist")
    
    errors = ""

    for r in results:
        if(r.startswith("**************")): 
            errors += r
    
    return errors
    
        
 
def synthDoctest(object:object, synth_object:object, environment: dict[str, Any]) -> bool:    
    '''
    Validates synth_object code to see if it passes doctests. 
    
    Returns if the doctests have passed.
    '''

    runnerResults : List[str] = []
    try: 
        #doctest.run_docstring_examples(synth_func, globs, verbose=True)

        # The below 5 lines of code (including for loop) is basically the commented line above, 
        # but this way, we can store results in a list by providing our own lambda object for out
        # out is a parameter of run that is a object that defines what to do with a processed result

        finder = DocTestFinder(verbose=False) 
        runner = DocTestRunner(verbose=True)

        format.pending_msg("Running tests in \"" + synth_object.__name__ + "\"...")
        for test in finder.find(synth_object, synth_object.__name__, globs = environment):
            runner.run(test, compileflags=None,  out = lambda x: runnerResults.append(x))
        
        # storing inner method objects to run doctests for them
        class_method_names = [] # the names
        class_methods = [] # the objects


        for method_name in dir(synth_object): 
            if callable(getattr(synth_object, method_name)) and not method_name.startswith('__'):
                environment[method_name] = getattr(synth_object, method_name)
                class_method_names.append(method_name)
                class_methods.append(getattr(synth_object, method_name))
        
        #running doctests for inner methods
        for i in range(len(class_method_names)):
            format.pending_msg("Running tests in \"" + class_method_names[i] + "\"...")
            for test in finder.find(class_methods[i], class_method_names[i], globs=environment):
                synth_object.__runningTest__ = test 
                runner.run(test, compileflags=None,  out = lambda x: runnerResults.append(x))

    except Exception as e:

        format.test_failure("𐄂 failed validation")
        format.test_failure(f"Ran into the following error when trying to run doctests: \n\n{e}")
        object.__query__.failed_to_run(traceback.format_exception(type(e), e, e.__traceback__))
        return False


    #1) Case when there are no tests: 
    if(len(runnerResults) == 0):
        format.warn_msg("No doctests provided to validate, moving onto property tests")
        return True


    #2)Condition where all tests pass
    if(not (hasErrors(runnerResults))):
        format.pending_msg("✓ All doctests pass, moving onto property tests now")
        return True
    
    
    #3)Case when there are some errors
    else: 
        format.test_failure("𐄂 failed validation: Doctest(s) failed")
        errors = getErrors(runnerResults)
        format.pending_msg("The following test(s) you wrote failed: ")
        format.test_failure(errors) 
        object.__query__.failed_test(errors)

        return False
            
