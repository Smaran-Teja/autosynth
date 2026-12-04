'''
Cache of validated synthesized code, stored in cache.pys in the current directory.

An entry is keyed on everything the generated code depends on: the object's stub source, its specifications,
its dependencies, and the model. Changing any of these means the object is synthesized again.
'''
import hashlib
import inspect
import pickle
from pathlib import Path

from .utils import ImportDep, ModuleDep, dependent_source, object_source, own_attr

CACHE_FILE = "cache.pys"

_entries = None  # loaded on first use


def _path() -> Path:
    return Path.cwd() / CACHE_FILE


def _load() -> dict:
    global _entries
    if _entries is None:
        path = _path()
        try:
            with open(path, "rb") as f:
                _entries = pickle.load(f)
        except FileNotFoundError:
            _entries = {}
        except Exception:
            _entries = {}  # unreadable cache: start over
    return _entries


def save():
    with open(_path(), "wb") as f:
        pickle.dump(_load(), f)


def _source(obj) -> str:
    try:
        return object_source(obj)
    except (OSError, TypeError):
        return f"{getattr(obj, '__name__', obj)!r}:{getattr(obj, '__doc__', '')!r}"


def _dependency_key(dep) -> str:
    if isinstance(dep, (ModuleDep, ImportDep)):
        return dep.import_line()
    try:
        return dependent_source(dep)
    except (OSError, TypeError):
        return repr(dep)


def key(obj) -> str:
    from .query import MODEL  # imported here to avoid a circular import

    parts = [
        MODEL,
        obj.__name__,
        _source(obj),
        *(_source(spec) for spec in own_attr(obj, "__pbt_specs__", [])),
        *(_source(spec) for spec in own_attr(obj, "__unittest_specs__", [])),
        *(_dependency_key(dep) for dep in own_attr(obj, "__synth_dependents__", [])),
    ]
    return hashlib.sha256("\0".join(parts).encode("utf-8")).hexdigest()


def lookup(key):
    return _load().get(key)


def store(key, value):
    _load()[key] = value
    save()
