"""
Test fixtures. The model is never called: Query.run is replaced with canned replies, keyed by the name of the
object being synthesized (one reply per attempt; the last reply repeats).
"""
import importlib.util
import sys
import textwrap

import pytest

from autosynth.src import cache, query, synth
from autosynth.src import globals as config


def code(source: str) -> str:
    '''A model reply containing source in a python code block.'''
    return "```python\n" + textwrap.dedent(source).strip("\n") + "\n```"


class FakeModel:
    def __init__(self):
        self.replies = {}        # object name -> list of replies
        self.conversations = {}  # object name -> the Query's conversation

    def reply(self, name, *replies):
        self.replies[name] = list(replies)

    def prompt(self, name) -> str:
        return self.conversations[name][0]["content"]

    def feedback(self, name) -> list[str]:
        '''Messages sent back to the model after failed attempts.'''
        return [m["content"] for m in self.conversations[name][1:] if m["role"] == "user"]

    def attempts(self, name) -> int:
        return sum(1 for m in self.conversations[name] if m["role"] == "assistant")


@pytest.fixture
def model(monkeypatch, tmp_path):
    fake = FakeModel()
    original_initial = query.Query.initial

    def initial(self, obj):
        self._name = obj.__name__
        fake.conversations[obj.__name__] = self.conversation
        original_initial(self, obj)

    def run(self):
        replies = fake.replies[self._name]
        attempt = sum(1 for m in self.conversation if m["role"] == "assistant")
        reply = replies[min(attempt, len(replies) - 1)]
        self.conversation.append({"role": "assistant", "content": reply})
        return reply

    monkeypatch.setattr(query.Query, "initial", initial)
    monkeypatch.setattr(query.Query, "run", run)
    return fake


@pytest.fixture(autouse=True)
def fresh_state(monkeypatch, tmp_path):
    '''Each test runs in an empty directory (no autosynth.json, no cache.pys) with clean framework state.'''
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(synth, "SYNTH_LIST", [])
    monkeypatch.setattr(synth, "SYNTHESIZED", {})
    monkeypatch.setattr(synth, "GROUPS", {})
    monkeypatch.setattr(cache, "_entries", None)
    for name, value in config.DEFAULTS.items():
        monkeypatch.setattr(config, name, value)
    monkeypatch.setattr(config, "HAS_CONFIG", False)
    monkeypatch.setattr(config, "ANTHROPIC_API_KEY", None)
    monkeypatch.setattr(config, "MOCK_OPENAI", None)
    monkeypatch.syspath_prepend(str(tmp_path))
    yield


@pytest.fixture
def run_module(tmp_path):
    '''
    Writes source to <tmp>/<name>.py and imports it as module <name> (registered in sys.modules, like a real
    import). Returns the module. Exceptions from the module (e.g. NotSynthesized) propagate.
    '''
    created = []

    def run(name, source):
        path = tmp_path / f"{name}.py"
        path.write_text(textwrap.dedent(source))
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        created.append(name)
        spec.loader.exec_module(module)
        return module

    yield run
    for name in created:
        sys.modules.pop(name, None)
