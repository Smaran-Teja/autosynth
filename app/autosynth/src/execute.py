def str_to_object(code : str, oname : str, globs):
    '''
    Runs code in globs (the module's globals) and returns the object it defines named oname.
    '''
    before = globs.get(oname)
    exec(code, globs)
    if globs.get(oname) is before:
        raise NameError(f"the code you returned does not define {oname}")
    return globs[oname]
