import json
import subprocess
import sys
import textwrap

import pytest

from autosynth import NotSynthesized
from autosynth.src import globals as config
from autosynth.src import query
from autosynth.src.response import extract
from autosynth.src.utils import remove_decorators

from conftest import code


# --- basic synthesis -------------------------------------------------------

def test_function_is_synthesized_and_bound(model, run_module):
    model.reply("add", code("def add(a, b):\n    return a + b"))
    mod = run_module("m_add", '''
        from autosynth import synth, synth_start

        @synth()
        def add(a, b):
            """
            >>> add(2, 3)
            5
            """

        synth_start()
    ''')
    assert mod.add(40, 2) == 42
    assert model.attempts("add") == 1


def test_failed_doctest_is_fed_back_and_retried(model, run_module):
    model.reply("add", code("def add(a, b):\n    return a - b"), code("def add(a, b):\n    return a + b"))
    mod = run_module("m_retry", '''
        from autosynth import synth, synth_start

        @synth()
        def add(a, b):
            """
            >>> add(2, 3)
            5
            """

        synth_start()
    ''')
    assert mod.add(2, 3) == 5
    assert model.attempts("add") == 2
    assert "add(2, 3)" in model.feedback("add")[0]


def test_failure_raises_and_leaves_module_unchanged(model, run_module):
    model.reply("add", code("HELPER = 1\ndef add(a, b):\n    return 0"))
    with pytest.raises(NotSynthesized):
        run_module("m_fail", '''
            from autosynth import synth, synth_start

            @synth(num_tries=2)
            def add(a, b):
                """
                >>> add(2, 3)
                5
                """

            synth_start()
        ''')
    mod = sys.modules["m_fail"]
    assert "HELPER" not in vars(mod)           # names defined by failed attempts are removed
    assert mod.add.__code__.co_name == "add" and mod.add(2, 3) is None  # the stub is back
    assert model.attempts("add") == 2


def test_bare_synth_decorator(model, run_module):
    model.reply("f", code("def f():\n    return 1"))
    mod = run_module("m_bare", '''
        from autosynth import synth, synth_start

        @synth
        def f():
            """
            >>> f()
            1
            """

        synth_start()
    ''')
    assert mod.f() == 1


def test_synth_start_with_nothing_registered(run_module):
    run_module("m_empty", "from autosynth import synth_start\nsynth_start()\n")


def test_old_synth_start_globals_argument_is_accepted(model, run_module):
    model.reply("f", code("def f():\n    return 1"))
    mod = run_module("m_oldapi", '''
        from autosynth import synth, synth_start

        @synth()
        def f():
            """
            >>> f()
            1
            """

        synth_start(globals())
    ''')
    assert mod.f() == 1


# --- classes ---------------------------------------------------------------

def test_subclass_of_synthesized_class(model, run_module):
    model.reply("Base", code("class Base:\n    def f(self):\n        return 1"))
    model.reply("Child", code("class Child(Base):\n    def g(self):\n        return 2"))
    mod = run_module("m_inherit", '''
        from autosynth import synth, synth_start, synthdepend

        @synth()
        class Base:
            def f(self):
                """
                >>> Base().f()
                1
                """

        @synth()
        @synthdepend(Base)
        class Child(Base):
            def g(self):
                """
                >>> Child().g()
                2
                """

        synth_start()
    ''')
    assert mod.Child().g() == 2 and mod.Child().f() == 1
    assert issubclass(mod.Child, mod.Base)
    assert "You know about the following existing code" not in model.prompt("Base")  # Child's dependencies didn't leak into Base


def test_classes_without_init_and_with_classmethods(model, run_module):
    model.reply("C", code('''
        class C:
            def __init__(self, v=3):
                self.v = v
            @classmethod
            def make(cls):
                return cls()
    '''))
    model.reply("D", code("class D:\n    def m(self):\n        return 5"))
    mod = run_module("m_classes", '''
        from autosynth import synth, synth_start

        @synth()
        class C:
            @classmethod
            def make(cls):
                """
                >>> C.make().v
                3
                """

        @synth()
        class D:
            def m(self):
                """
                >>> D().m()
                5
                """

        synth_start()
    ''')
    assert mod.C.make().v == 3 and mod.D().m() == 5
    assert ">>> C.make().v" in mod.C.make.__doc__  # stub docstring copied onto the generated method


def test_method_doctests_are_run(model, run_module):
    model.reply("Box", code("class Box:\n    def size(self):\n        return 0"), code("class Box:\n    def size(self):\n        return 1"))
    mod = run_module("m_methoddoc", '''
        from autosynth import synth, synth_start

        @synth()
        class Box:
            def size(self):
                """
                >>> Box().size()
                1
                """

        synth_start()
    ''')
    assert mod.Box().size() == 1
    assert model.attempts("Box") == 2


def test_missing_method_is_fed_back(model, run_module):
    model.reply("E", code("class E:\n    def a(self):\n        return 1"),
                code("class E:\n    def a(self):\n        return 1\n    def b(self):\n        return 2"))
    mod = run_module("m_missing", '''
        from autosynth import synth, synth_start

        @synth()
        class E:
            def a(self):
                """
                >>> E().a()
                1
                """
            def b(self):
                """
                >>> E().b()
                2
                """

        synth_start()
    ''')
    assert mod.E().b() == 2
    assert "missing the method b" in model.feedback("E")[0]


def test_dataclass_decorator_in_reply_is_kept(model, run_module):
    model.reply("P", code("@dataclass\nclass P:\n    x: int\n    y: int"))
    mod = run_module("m_dataclass", '''
        from dataclasses import dataclass
        from autosynth import synth, synth_start, synthdepend

        @synth()
        @synthdepend(dataclass)
        class P:
            """
            >>> P(1, 2) == P(1, 2)
            True
            """

        synth_start()
    ''')
    assert mod.P(1, 2) == mod.P(1, 2)


def test_reply_of_wrong_kind_is_fed_back(model, run_module):
    model.reply("K", code("def K():\n    return 1"), code("class K:\n    pass"))
    run_module("m_kind", '''
        from autosynth import synth, synth_start

        @synth()
        class K:
            pass

        synth_start()
    ''')
    assert "must be a class" in model.feedback("K")[0]


def test_reply_that_does_not_define_the_object_is_fed_back(model, run_module):
    model.reply("f", code("def g():\n    return 1"), code("def f():\n    return 1"))
    run_module("m_undefined", '''
        from autosynth import synth, synth_start

        @synth()
        def f():
            """
            >>> f()
            1
            """

        synth_start()
    ''')
    assert "does not define f" in model.feedback("f")[0]


# --- module namespace ------------------------------------------------------

def test_doctests_do_not_overwrite_module_names(model, run_module):
    model.reply("Box", code('''
        class Box:
            def __init__(self):
                self.items = []
            def insert(self, x):
                self.items.append(x)
    '''))
    mod = run_module("m_pollute", '''
        from autosynth import synth, synth_start

        def insert(xs, x):
            return xs + [x]

        @synth()
        class Box:
            def insert(self, x):
                """
                >>> b = Box(); b.insert(1); b.items
                [1]
                """

        synth_start()
    ''')
    assert mod.insert([1], 2) == [1, 2]


def test_generated_import_is_fed_back_and_retried(model, run_module):
    model.reply("sq", code("def sq(x):\n    import math\n    return math.sqrt(x)"), code("def sq(x):\n    return x ** 0.5"))
    mod = run_module("m_import", '''
        from autosynth import synth, synth_start

        @synth()
        def sq(x):
            """
            >>> sq(4)
            2.0
            """

        synth_start()
    ''')
    assert mod.sq(9) == 3.0
    assert "Disallowed import" in model.feedback("sq")[0]


# --- dependencies and prompts ----------------------------------------------

def test_multiline_synthdepend_is_removed_from_prompt(model, run_module):
    model.reply("a", code("def a():\n    return 1"))
    model.reply("b", code("def b():\n    return a() + 1"))
    run_module("m_multiline", '''
        from autosynth import synth, synth_start, synthdepend

        @synth()
        def a():
            """
            >>> a()
            1
            """

        @synth()
        @synthdepend(
            a,
        )
        def b():
            """
            >>> b()
            2
            """

        synth_start()
    ''')
    prompt = model.prompt("b")
    assert "synthdepend" not in prompt and "@synth" not in prompt
    assert "return 1" in prompt  # a's synthesized source is shown as a dependency
    assert "    a,\n)" not in prompt


def test_dependency_kinds_in_prompt(model, run_module):
    model.reply("f", code("def f(x):\n    return dt.timedelta(days=x).days + m.floor(1.5) + Money(1).c"))
    run_module("m_deps", '''
        import math as m
        import datetime as dt
        from datetime import timedelta as td
        from autosynth import synth, synth_start, synthdepend

        class Money:
            def __init__(self, c):
                self.c = c

        @synth()
        @synthdepend(m, dt, td, Money)
        def f(x):
            """
            >>> f(2)
            4
            """

        synth_start()
    ''')
    prompt = model.prompt("f")
    assert "import math as m" in prompt
    assert "import datetime as dt" in prompt
    assert "from datetime import timedelta as td" in prompt
    assert "class Money" in prompt


def test_local_dependencies_in_imported_module_show_source(model, run_module):
    model.reply("cents", code("def cents(m):\n    return m.c"))
    run_module("m_lib", '''
        from autosynth import synth, synth_start, synthdepend

        class Money:
            def __init__(self, c):
                self.c = c

        @synth()
        @synthdepend(Money)
        def cents(m):
            """
            >>> cents(Money(5))
            5
            """

        synth_start()
    ''')
    assert "class Money" in model.prompt("cents")
    assert "from m_lib import Money" not in model.prompt("cents")


def test_groups(model, run_module):
    model.reply("total", code("def total():\n    return ONE + two()"))
    mod = run_module("m_groups", '''
        from autosynth import synth, synth_start, synthdepend, group

        ONE = 1

        @group("g")
        def two():
            return 2

        @synth()
        @synthdepend("g")
        def total():
            """
            >>> total()
            3
            """

        synth_start()
    ''')
    assert mod.total() == 3
    assert "def two" in model.prompt("total")


def test_unknown_group_raises(run_module):
    with pytest.raises(ValueError, match="no group named"):
        run_module("m_nogroup", '''
            from autosynth import synth, synthdepend

            @synth()
            @synthdepend("nope")
            def f():
                pass
        ''')


def test_dependency_on_later_synth_object_raises(model, run_module):
    with pytest.raises(NotSynthesized, match="has not been synthesized"):
        run_module("m_order", '''
            from autosynth import synth, synth_start, synthdepend

            @synth()
            def later():
                pass

            @synth()
            @synthdepend(later)
            def uses():
                pass

            # make 'uses' come first, as if its dependency were defined after it
            import autosynth.src.synth as s
            s.SYNTH_LIST.reverse()
            synth_start()
        ''')


# --- specifications --------------------------------------------------------

def test_property_and_unit_tests_are_run(model, run_module):
    model.reply("double", code("def double(x):\n    return x + x if x < 5 else 0"), code("def double(x):\n    return 2 * x"))
    mod = run_module("m_specs", '''
        import unittest
        from hypothesis import given, strategies as st
        from autosynth import synth, synth_start, specifies

        @synth()
        def double(x):
            """Doubles x"""

        @specifies("double")
        @given(st.integers(min_value=0, max_value=50))
        def double_prop(x):
            assert double(x) == 2 * x

        @specifies("double")
        class DoubleTest(unittest.TestCase):
            def test_one(self):
                self.assertEqual(double(1), 2)

        synth_start()
    ''')
    assert mod.double(21) == 42
    assert model.attempts("double") == 2
    prompt = model.prompt("double")
    assert "def double_prop" in prompt and "class DoubleTest" in prompt
    assert "@specifies" not in prompt and "@given" in prompt


def test_specifies_typo_raises(model, run_module):
    model.reply("f", code("def f():\n    return 1"))
    with pytest.raises(ValueError, match="don't match any @synth object: ff"):
        run_module("m_typo", '''
            from autosynth import synth, synth_start, specifies

            @synth()
            def f():
                pass

            @specifies("ff")
            def prop():
                assert f() == 1

            synth_start()
        ''')


def test_specifies_before_synth(model, run_module):
    model.reply("f", code("def f():\n    return 1"))
    run_module("m_specfirst", '''
        from autosynth import synth, synth_start, specifies

        @specifies("f")
        def prop():
            assert f() == 1

        @synth()
        def f():
            pass

        synth_start()
    ''')
    assert "def prop" in model.prompt("f")


# --- config ----------------------------------------------------------------

def test_config_defaults_without_file():
    config.ensure_loaded()
    assert config.BASE_NUM_ATTEMPTS == 3 and config.CACHE_FLAG is False


def test_config_file_and_validation(tmp_path):
    (tmp_path / "autosynth.json").write_text(json.dumps({"BASE_NUM_ATTEMPTS": 5, "OPENAI_API_KEY": "old"}))
    config.ensure_loaded()
    assert config.BASE_NUM_ATTEMPTS == 5 and config.SHOW_GPT_CONTENT is False

    (tmp_path / "bad.json").write_text(json.dumps({"CACHE_FLAG": "yes"}))
    with pytest.raises(ValueError, match="CACHE_FLAG"):
        config.load_config("bad.json")
    with pytest.raises(FileNotFoundError):
        config.load_config("missing.json")


# --- cache -----------------------------------------------------------------

CACHED_MODULE = '''
    from autosynth import synth, synth_start

    @synth()
    def f():
        """
        >>> f()
        {expected}
        """

    synth_start()
'''


def test_cache_flag_from_config_is_used(model, run_module, tmp_path):
    (tmp_path / "autosynth.json").write_text(json.dumps({"CACHE_FLAG": True}))
    model.reply("f", code("def f():\n    return 1"))
    run_module("m_cache1", CACHED_MODULE.format(expected=1))
    assert (tmp_path / "cache.pys").exists()

    model.conversations.clear()
    run_module("m_cache2", CACHED_MODULE.format(expected=1))
    assert "f" not in model.conversations  # served from cache, no model call


def test_cache_is_invalidated_when_spec_changes(model, run_module, tmp_path):
    (tmp_path / "autosynth.json").write_text(json.dumps({"CACHE_FLAG": True}))
    model.reply("f", code("def f():\n    return 1"))
    run_module("m_cache3", CACHED_MODULE.format(expected=1))

    model.reply("f", code("def f():\n    return 2"))
    mod = run_module("m_cache4", CACHED_MODULE.format(expected=2))
    assert mod.f() == 2


def test_no_cache_file_without_caching(model, run_module, tmp_path):
    model.reply("f", code("def f():\n    return 1"))
    run_module("m_nocache", CACHED_MODULE.format(expected=1))
    assert not (tmp_path / "cache.pys").exists()


# --- API call --------------------------------------------------------------

class FakeAnthropic:
    calls = []

    def __init__(self, **kwargs):
        self.kwargs = kwargs
        self.beta = self
        self.messages = self

    def create(self, **kwargs):
        FakeAnthropic.calls.append(kwargs)
        block = type("Block", (), {"type": "text", "text": code("def f():\n    return 1")})()
        return type("Resp", (), {"stop_reason": "end_turn", "stop_details": None, "content": [block]})()


def test_api_request_shape(monkeypatch, run_module):
    FakeAnthropic.calls = []
    monkeypatch.setattr(query.anthropic, "Anthropic", FakeAnthropic)
    mod = run_module("m_api", '''
        from autosynth import synth, synth_start

        @synth()
        def f():
            """
            >>> f()
            1
            """

        synth_start()
    ''')
    assert mod.f() == 1
    (call,) = FakeAnthropic.calls
    assert call["model"] == query.MODEL
    assert call["system"] and call["messages"][0]["role"] == "user"
    assert all(m["role"] in ("user", "assistant") for m in call["messages"])


def test_api_errors_propagate_instead_of_being_retried(monkeypatch, run_module):
    class Boom(Exception):
        pass

    class FailingAnthropic(FakeAnthropic):
        def create(self, **kwargs):
            raise Boom("credit balance too low")

    monkeypatch.setattr(query.anthropic, "Anthropic", FailingAnthropic)
    with pytest.raises(Boom):
        run_module("m_apierr", '''
            from autosynth import synth, synth_start

            @synth()
            def f():
                pass

            synth_start()
        ''')


# --- helpers ---------------------------------------------------------------

@pytest.mark.parametrize("reply, expected", [
    ("```python\ndef f():\n    return 1\n```", "def f():\n    return 1"),
    ("Here you go:\n``` python\n@dataclass\nclass P:\n    x: int\n```\nDone.", "@dataclass\nclass P:\n    x: int"),
    ("```\nX = 1\ndef f():\n    return X\n```\n```python\ndef g(): pass\n```", "X = 1\ndef f():\n    return X"),
    ("def f():\n    return 1", "def f():\n    return 1"),
    ("```text\nnot code\n```\n```python\ndef f(): pass\n```", "def f(): pass"),
])
def test_extract(reply, expected):
    assert extract(reply) == expected


def test_remove_decorators_keeps_other_decorators():
    src = textwrap.dedent('''
        @synth(num_tries=2)
        @synthdepend(
            a,
            b,
        )
        @dataclass
        class P:
            @staticmethod
            def s():
                pass
    ''')
    out = remove_decorators(src)
    assert "synth" not in out and "a," not in out
    assert "@dataclass" in out and "@staticmethod" in out


def test_run_as_script_outside_repo(tmp_path):
    '''A script run directly (as __main__) from an unrelated directory, using the MOCK hook.'''
    script = tmp_path / "script.py"
    script.write_text(textwrap.dedent('''
        from autosynth.src import globals as g
        g.MOCK_OPENAI = "```python\\ndef add(a, b):\\n    return a + b\\n```"
        from autosynth import synth, synth_start

        @synth
        def add(a, b):
            """
            >>> add(2, 3)
            5
            """

        synth_start()
        print("RESULT", add(40, 2))
    '''))
    out = subprocess.run([sys.executable, str(script)], cwd=tmp_path, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    assert "RESULT 42" in out.stdout
    assert not (tmp_path / "cache.pys").exists()


def test_dotenv_in_working_directory_is_loaded(tmp_path):
    '''A .env in the directory a script is run from (or a parent) is loaded, even when the script lives elsewhere.'''
    (tmp_path / ".env").write_text("AUTOSYNTH_DOTENV_PROBE=found\n")
    (tmp_path / "sub").mkdir()
    script = tmp_path / "sub" / "s.py"
    script.write_text("import os, autosynth\nprint(os.environ.get('AUTOSYNTH_DOTENV_PROBE'))\n")
    env = {k: v for k, v in __import__("os").environ.items() if k != "AUTOSYNTH_DOTENV_PROBE"}
    for cwd in (tmp_path, tmp_path / "sub"):
        out = subprocess.run([sys.executable, str(script)], cwd=cwd, capture_output=True, text=True, env=env)
        assert out.stdout.strip() == "found", out.stderr
