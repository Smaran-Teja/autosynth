import re

_FENCE = re.compile(r"^[ \t]*```[ \t]*(\w*)[ \t]*$")


def extract(text: str) -> str:
    '''
    Returns the code from the model's response: the contents of the first ```python (or untagged) code block,
    or the whole response if it has no code block.
    '''
    if text is None:
        return ""
    if "```" not in text:
        # in this case, our best guess is that it actually just gave us the literal code
        return text

    out = []
    state = "outside"  # outside a block / inside a python block / inside some other block
    for line in text.split("\n"):
        fence = _FENCE.match(line)
        if state == "outside":
            if fence:
                state = "python" if fence.group(1).lower() in ("", "python", "py", "python3") else "other"
            continue
        if state == "other":
            if fence and fence.group(1) == "":
                state = "outside"
            continue
        if fence and fence.group(1) == "":
            break
        out.append(line)
    return "\n".join(out)
