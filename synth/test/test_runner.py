import os
from importlib import import_module
from contextlib import redirect_stdout
from io import StringIO
import traceback

import synth.lib.globals

synth.lib.globals.CACHE_FLAG = False

## Get all files in the test/examples subdirectory
file_list = os.listdir("synth/test/tests")

## Get only python files
files = [file for file in file_list if file.endswith("_mock.py")]

## Loop through all examples
for file in files:

    base_filename = os.path.splitext(file)[0]
    print(file, end="")

    file_path = "synth.test.tests." + base_filename

    test_output = StringIO()

    try:
        with redirect_stdout(test_output):
            import_module(file_path)
        print(" ✓")
    except Exception as e:
        print(" 𐄂")
        print(f"Test failed with {traceback.format_exception(type(e), e, e.__traceback__)}")
        print("Stdout for failed test: ")
        print(test_output.getvalue())
