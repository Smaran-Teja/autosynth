

def extract(str, only = ("class", "def")):
    if not "```" in str:
        # in this case, our best guess is that it actually just
        # gave us the literal code
        return str

    out = []
    phase = "pre"
    for l in str.split("\n"):
        if phase == "pre" and l.startswith("```python"):
            phase = "code"
            continue
        if phase == "pre" and l.startswith("``` python"):
            phase = "code"
            continue
        if phase == "pre" and l.startswith("```"):
            phase = "code"
            continue
        if phase == "code" and l.startswith("def") and "def" in only:
            phase = "def"
            out.append(l)
            continue
        if phase == "code" and l.startswith("class") and "class" in only:
            phase = "class"
            out.append(l)
            continue
        if phase == "code" and l.startswith("```"):
            phase = "pre"
            continue
        if phase == "def" and l.startswith("```"):
            break
        if phase == "def":
            out.append(l)
        if phase == "class" and l.startswith("```"):
            break
        if phase == "class":
            out.append(l)
    return "\n".join(out)
