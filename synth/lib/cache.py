from pathlib import Path

import pickle
import hashlib
import dataclasses
import dis

def save():
    pickle.dump(SYNTH, open("cache.pys","wb"))

SYNTH = {}
if not Path("cache.pys").exists():
    save()
else:
    SYNTH = pickle.load(open("cache.pys", "rb"))

def key(v):
    if callable(v):
        return fnkey(v)
    elif dataclasses.is_dataclass(v):
        return clskey(v)
    else:
        return genkey(v)

def genkey(v):
    k = (v.__name__, v.__doc__)

def clskey(cls):
    flds = [(field.name, field.type) for field in dataclasses.fields(cls)]

    k = (cls.__name__, cls.__doc__, flds)
    return hashlib.sha256(bytes(str(k), "utf-8")).hexdigest()

def fnkey(fn):
    def mkey(v):
        if callable(v):
            return fnkey(v)
        else:
            return v
    if fn.__name__ == "<lambda>":
        # Potentially we should always do this, but for lambdas,
        # we use the actual code as part of the cache, since we
        # have _nothing_ else.
        pkey = dis.Bytecode(fn).dis()
    else:
        pkey = fn.__name__

    k = (pkey, fn.__doc__)
    return hashlib.sha256(bytes(str(k), "utf-8")).hexdigest()

def lookup(key):
    return SYNTH.get(key)

def store(key, value):
    SYNTH[key] = value
    save()
