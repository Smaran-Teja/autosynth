import os
from openai import OpenAI
from typing import List
from . import utils
from . import format_utils as format
from . import globals
from inspect import getsourcelines
from dotenv import load_dotenv
import re 

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class Query:
    def __init__(self):
        self.conversation = [{"role": "system", "content": "You are an assistant who completes Python functions or classes given names, docstrings, and assertions that must pass. You must pay attention to any doctests given in the docstring, and also to any property-based tests given separately."}]
        self.dependents = [] # array of object the requested synthesized objects could depend on

    def initial(self,object):
        # Stringifying all the dependencies
        if object.__synth_dependents__ != []:
            str_dependents = utils.stringify_dependents(object.__synth_dependents__)
        else:
            str_dependents = ""

        str_dependents += "\n"
        str_dependents += utils.class_func_str(object)

        # Stringify specifications
        str_specs_pbt = ""
        if hasattr(object, "__pbt_specs__"):
            str_specs_pbt += "\n```python\n"
            for spec in object.__pbt_specs__: # spec: function
                code, line_no = getsourcelines(spec) 
                str_specs_pbt += ''.join(code) + "\n"
            
            str_specs_pbt += "```\n"
        

        str_specs_unittest = ""

        if hasattr(object, "__unittest_specs__"):
            str_specs_unittest += "\n```python\n"
            for spec in object.__unittest_specs__: # spec: function
                code, line_no = getsourcelines(spec) 
                str_specs_unittest += ''.join(code) + "\n"
            
            str_specs_unittest += "```\n" 


        # Stringify imports
        str_modules = "Assume that your code will be inserted into a file with the following lines of imports at the top of the file. You may use any of these imports if needed." \
                    + "In your code, YOU SHOULD NOT RE-IMPORT THESE MODULES. You also STRICTLY MUST NOT import/use ANY other modules than the ones we tell you about."\
                    + "Use the module(s) exactly as they are imported, or else your code WILL FAIL. These are the existing imports at the top of the file: \n\n"
        
        str_modules += "```\n"

        for (frm, imp, az, _) in globals.IMPORTS:
            if (frm != ""):
                str_modules += f"from {frm} "

            str_modules += f"import {imp} "

            if (az != ""):
                str_modules += f"as {az}"
            
            str_modules += "\n"

            

        str_modules += "```\n\n"

        




        specs_query = ""

        if str_specs_pbt != "":
            specs_query += "\n \n You are given these property-based specifications: \n " + str_specs_pbt
        

        if str_specs_unittest != "":
            specs_query +="\n \n You are given these unittest specifications: \n " + str_specs_unittest
        
        user = {"role": "user", "content": (("{} ```python\n{}:\n  ```"
                                            +"\IMPORTANT: Please ONLY include code for the function or class required;"
                                            +" Do NOT explain it or include the code for any extra functions and/or classes we said you know about."
                                            +" It is VITAL that you DO NOT include prior code that we already told you about in your response. You should ONLY WRITE THE FUNCTION/CLASS we ask you to. \n\n"
                                            +"{}\n"
                                            +"{}\n").format(str_dependents, ''.join(getsourcelines(object)[0]), specs_query, str_modules))}

        self.conversation.append(user)

    def failed_to_run(self,err):
        self.conversation.append({"role": "user", "content": ("The code you generated failed with the following error: {}\n Can you try again?".format(err))})

    def failed_test(self,test):
        self.conversation.append({"role": "user", "content": ("The code you generated failed one or more of the test cases we gave you as an assertion:\n {}\n Can you try again?".format(test))})

    def run(self):
        # Visualization conversation sent
        if (globals.SHOW_GPT_CONTENT):
            format.header("This is the query sent to OPEN AI:")
        for chat in self.conversation:
            format.gpt_send(chat, globals.SHOW_GPT_CONTENT)

        ## using regex for markdown, parsing
        if globals.MOCK_OPENAI is not None:
            if re.match(r"```python\n.*\n```", globals.MOCK_OPENAI, re.DOTALL):
                resp =  {"role": "mock", "content": globals.MOCK_OPENAI}
            else:
                print(format.util.reset, format.colors.red, "This is an incorrectly formatted markdown string")
                return
        else:
        # Request response from OPEN AI and extract the content recieved
            resp = client.chat.completions.create(model="gpt-4o", messages=self.conversation).choices[0].message.model_dump()
            # model_dump() includes these fields that make subsequent queries fail
            del resp["tool_calls"]
            del resp["function_call"]
        # Store response from OPEN AI into this Query's conversation
        self.conversation.append(resp)
        return resp["content"]
