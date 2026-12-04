import anthropic
from . import utils as utils
from . import format_utils as format
from . import globals
import re 

MODEL = "claude-opus-5-5"

class Query:
    def __init__(self):
        self.conversation = [] # user/assistant turns only; the system prompt is sent separately
        self.system = ("You are an assistant who completes Python functions or classes given names, docstrings, and assertions that must pass. You must pay attention to any doctests given in the docstring, and also to any property-based tests/unittest classes given separately.")
        self.dependents = [] # array of object the requested synthesized objects could depend on

    def initial(self,object):
        # Stringifying all the dependencies
        dependents = utils.own_attr(object, "__synth_dependents__", [])
        str_dependents = utils.stringify_dependents(dependents) if dependents else ""
        str_dependents += "\n"

        # Stringify specifications
        def specs_block(specs):
            if not specs:
                return ""
            return "\n```python\n" + "\n".join(utils.object_source(spec) for spec in specs) + "```\n"

        str_specs_pbt = specs_block(utils.own_attr(object, "__pbt_specs__", []))
        str_specs_unittest = specs_block(utils.own_attr(object, "__unittest_specs__", []))

        specs_query = ""

        if str_specs_pbt != "":
            specs_query += "\n \n You are given these property-based specifications: \n " + str_specs_pbt

        if str_specs_unittest != "":
            specs_query +="\n \n You are given these unittest specifications: \n " + str_specs_unittest

        object_code = utils.object_source(object)

        user = {"role": "user", "content": (("{}\nPlease return a complete version of this code, where all `pass` have been filled in:\n```python\n{}```"
                                            +"\nIMPORTANT: Please ONLY include a complete version of the code for the function or class required; do not include dependencies;"
                                            +" Do NOT explain it or include the code for any extra functions and/or classes we said you know about."
                                            +"{}\n").format(str_dependents, object_code, specs_query))}

        self.conversation.append(user)

    def failed_to_run(self,err):
        self.conversation.append({"role": "user", "content": ("The code you generated failed with the following error: {}\n Can you try again?".format(err))})

    def failed_test(self,test):
        self.conversation.append({"role": "user", "content": ("The code you generated failed one or more of the test cases we gave you as an assertion:\n {}\n Can you try again?".format(test))})

    def run(self):
        # Visualization conversation sent
        if (globals.SHOW_GPT_CONTENT):
            format.header("This is the query sent to Claude:")
        for chat in self.conversation:
            format.gpt_send(chat, globals.SHOW_GPT_CONTENT)

        ## using regex for markdown, parsing
        if globals.MOCK_OPENAI is not None:
            if re.match(r"```python\n.*\n```", globals.MOCK_OPENAI, re.DOTALL):
                self.conversation.append({"role": "assistant", "content": globals.MOCK_OPENAI})
                return globals.MOCK_OPENAI
            else:
                print(format.util.reset, format.colors.red, "This is an incorrectly formatted markdown string")
                return

        # Credentials: ANTHROPIC_API_KEY in config (optional), else the environment / `ant auth login`
        if globals.ANTHROPIC_API_KEY:
            client = anthropic.Anthropic(api_key=globals.ANTHROPIC_API_KEY)
        else:
            client = anthropic.Anthropic()

        response = client.beta.messages.create(
            model=MODEL,
            max_tokens=16000,
            system=self.system,
            messages=self.conversation,
            output_config={"effort": "high"}, # this model defaults to "medium"
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default", # if a request is declined, the API retries it on a fallback model
        )

        if response.stop_reason == "refusal":
            raise RuntimeError(f"Claude declined the request: {response.stop_details}")

        # Keep the full reply (including thinking blocks) so later retry turns remain valid
        self.conversation.append({"role": "assistant", "content": response.content})
        return format.text_of(response.content)
