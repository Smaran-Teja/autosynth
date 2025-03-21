import math
from abc import ABC, abstractmethod
from dataclasses import dataclass
import random
from matplotlib import pyplot as plt
from datetime import datetime
from datetime import timedelta
import json


BASE_NUM_ATTEMPTS = None
CACHE_FLAG = None
SHOW_GPT_CONTENT = None
MOCK_OPENAI = None
OPENAI_API_KEY = None
HAS_CONFIG = False

IMPORTS = [
  # 4-tuples of form ({from: str}, {import: str}, {as: str}, {lib: library module})
  # if there is no "from" clause, leave as empty string
  # if there is no "as" clause, leave as empty string

  ("", "math", "", math),
  ("", "random", "", random),
  ("abc", "ABC", "", ABC),
  ("abc","abstractmethod", "", abstractmethod),
  ("dataclasses","dataclass", "", dataclass),
  ("matplotlib", "pyplot", "plt", plt),
  ("datetime", "datetime", "", datetime),
  ("datetime", "timedelta", "", timedelta),
]

  
def load_config(json_path: str):
  '''
  Load and set the configuration parameters from the provided json file path
  '''
  global HAS_CONFIG
  HAS_CONFIG = True
  # Open and read the JSON file
  with open(json_path, 'r') as file:
    global OPENAI_API_KEY
    global CACHE_FLAG
    global SHOW_GPT_CONTENT
    global BASE_NUM_ATTEMPTS

    data = json.load(file)  # Parse JSON into a dictionary
    if not ("OPENAI_API_KEY" in data):
        raise Exception("Required field OPENAI_API_KEY not present in json data")
    
    if not ("BASE_NUM_ATTEMPTS" in data):
        raise Exception("Required field BASE_NUM_ATTEMPTS not present in json data")
    
    if not ("CACHE_FLAG" in data):
        raise Exception("Required field CACHE_FLAG not present in json data")
    
    if not ("SHOW_GPT_CONTENT" in data):
        raise Exception("Required field SHOW_GPT_CONTENT not present in json data")
    
    OPENAI_API_KEY = data["OPENAI_API_KEY"]
    BASE_NUM_ATTEMPTS = data["BASE_NUM_ATTEMPTS"]
    CACHE_FLAG = data["CACHE_FLAG"]
    SHOW_GPT_CONTENT = data["SHOW_GPT_CONTENT"]
  
    
    
