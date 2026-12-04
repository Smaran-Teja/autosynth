import json
import os

# Settings. Defaults apply when there is no config file or a field is missing from it.
DEFAULTS = {
    "BASE_NUM_ATTEMPTS": 3,     # attempts per object, unless @synth(num_tries=...) says otherwise
    "CACHE_FLAG": False,        # cache validated code, unless @synth(cache=...) says otherwise
    "SHOW_GPT_CONTENT": False,  # print the prompts sent to / responses received from the model
}

BASE_NUM_ATTEMPTS = DEFAULTS["BASE_NUM_ATTEMPTS"]
CACHE_FLAG = DEFAULTS["CACHE_FLAG"]
SHOW_GPT_CONTENT = DEFAULTS["SHOW_GPT_CONTENT"]
ANTHROPIC_API_KEY = None # optional; if unset, the SDK uses the ANTHROPIC_API_KEY env var or an `ant auth login` sign-in
MOCK_OPENAI = None # testing hook: a markdown code block returned instead of calling the model
HAS_CONFIG = False

DEFAULT_CONFIG_FILE = "autosynth.json"


def load_config(json_path: str = None):
  '''
  Load settings from the given JSON file. With no path, autosynth.json in the current directory is used if it
  exists; otherwise the defaults apply. An explicitly given path must exist.
  '''
  global HAS_CONFIG, BASE_NUM_ATTEMPTS, CACHE_FLAG, SHOW_GPT_CONTENT, ANTHROPIC_API_KEY

  data = {}
  if json_path is None:
    if os.path.isfile(DEFAULT_CONFIG_FILE):
      json_path = DEFAULT_CONFIG_FILE
  elif not os.path.isfile(json_path):
    raise FileNotFoundError(f"autosynth: config file not found: {os.path.abspath(json_path)}")

  if json_path is not None:
    with open(json_path, 'r') as file:
      data = json.load(file)
    if not isinstance(data, dict):
      raise ValueError(f"autosynth: {json_path} must contain a JSON object")

  settings = {**DEFAULTS, **{k: v for k, v in data.items() if k in DEFAULTS}}

  if not (isinstance(settings["BASE_NUM_ATTEMPTS"], int) and settings["BASE_NUM_ATTEMPTS"] >= 1):
    raise ValueError("autosynth: BASE_NUM_ATTEMPTS must be a positive integer")
  for flag in ("CACHE_FLAG", "SHOW_GPT_CONTENT"):
    if not isinstance(settings[flag], bool):
      raise ValueError(f"autosynth: {flag} must be true or false")

  BASE_NUM_ATTEMPTS = settings["BASE_NUM_ATTEMPTS"]
  CACHE_FLAG = settings["CACHE_FLAG"]
  SHOW_GPT_CONTENT = settings["SHOW_GPT_CONTENT"]
  ANTHROPIC_API_KEY = data.get("ANTHROPIC_API_KEY")
  HAS_CONFIG = True


def ensure_loaded(json_path: str = None):
  '''
  Loads the config the first time it's needed; later calls are ignored unless an explicit path is given.
  '''
  if not HAS_CONFIG or json_path is not None:
    load_config(json_path)
