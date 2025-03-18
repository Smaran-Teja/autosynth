def str_to_object(code : str, oname : str, globs):
    exec(code, globs)
    return globs[oname]
