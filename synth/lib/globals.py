import math
from abc import ABC, abstractmethod
from dataclasses import dataclass
import random
from matplotlib import pyplot as plt
from datetime import datetime
from datetime import timedelta


BASE_NUM_ATTEMPTS = 3
CACHE_FLAG = False
SHOW_GPT_CONTENT = True
MOCK_OPENAI = None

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