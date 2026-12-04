import os
import sys

fmt_str = "\033[%dm%s"
class colors:
  black = 30
  red = 31
  green = 32
  magenta = 35
  blue = 34
  orange = 33
  white = 37

class util:
  reset = "\033[0m"
  bold = 1

def hr():
  print()
  term_size = os.get_terminal_size()
  hr = '=' * (term_size.columns - 3)
  result = fmt_str % (colors.green, hr)
  result += util.reset
  print(result, end="\n")
  sys.stdout.flush()

def pending_msg(str, end = "\n"):
  result = fmt_str % (colors.green, str)
  result += util.reset
  print(result, end=end)
  sys.stdout.flush()

def title_msg(str, end = "\n"):
  result = fmt_str % (colors.white, str + "  ")
  result = fmt_str % (util.bold, result)
  result += util.reset
  print(result, end=end)

def warn_msg(str, end = "\n"):
  result = fmt_str % (colors.orange, str + "  ")
  result += util.reset
  print(result, end=end)

def test_failure(str):
  result = fmt_str % (colors.red, str)
  result += util.reset
  print(result, end="\n")
  sys.stdout.flush()

def header(str):
  print()
  result = fmt_str % (colors.green, str)
  result = fmt_str % (util.bold, result)
  result += util.reset
  print(result, end="\n")
  print()

def gpt_header(str):
  result = fmt_str % (colors.magenta, str + "  ")
  result = fmt_str % (util.bold, result)
  result += util.reset
  print(result, end="\n")

def text_of(content):
  '''
  Returns the text of a message's content, which is either a string or a list of content blocks
  '''
  if isinstance(content, str):
    return content
  return "".join(block.text for block in content if block.type == "text")

def gpt_send(str, flag):
  if (flag):
    gpt_header(str["role"])
    result = fmt_str % (colors.magenta, text_of(str["content"]))
    print(result, end="\n")

def gpt_retrieve(str, flag):
  if (flag):
    header("This is the response from Claude:")
    result = fmt_str % (colors.magenta, str)
    print(result, end="\n")

def gpt_code(str, flag):
  if (flag):
    header("This is the code retrieved from Claude:")
    result = fmt_str % (colors.blue, str)
    print(result, end="\n\n\n")

# print(Colors.red, Util.bold, Util.italics, "Hello World")
