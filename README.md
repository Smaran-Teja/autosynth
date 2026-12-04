# autosynth

LLM-assisted program synthesis for Python. You write the skeleton: signatures, purpose statements,
doctests, unit tests and property tests. autosynth asks Claude for implementations and keeps only code that
passes all of your tests, retrying with the failures as feedback.

```python
from autosynth import synth, synth_start

@synth
def gcd(a, b):
    """
    Purpose: the greatest common divisor of a and b.

    >>> gcd(15, 25)
    5
    >>> gcd(-45, -15)
    15
    """

synth_start()        # synthesizes gcd, validates it, and binds it in place of the stub

print(gcd(12, 18))   # 6
```

## Install

Requires Python 3.10+.

```bash
pip install git+https://github.com/Smaran-Teja/autosynth
# or, from a checkout:
pip install .
```

## Credentials

autosynth calls the Claude API (model `claude-opus-5-5`), billed to a Claude Console account. Either:

- sign in once with the Anthropic CLI: `ant auth login` (install it with `brew install anthropics/tap/ant`), or
- set `ANTHROPIC_API_KEY` in your environment (a `.env` file in the working directory also works).

## Writing specifications

| Decorator | Use |
|---|---|
| `@synth` / `@synth(num_tries=3, cache=True)` | Marks a function or class stub to synthesize. Its docstrings (including method docstrings) hold the purpose statement and doctests. |
| `@specifies("name")` | Attaches a property test (e.g. a Hypothesis `@given` function) or a `unittest.TestCase` class to the `@synth` object called `name`. |
| `@synthdepend(...)` | Declares what the implementation may use: functions/classes from your module (shown to the model as source), other `@synth` objects, modules (`math`, `plt`), objects imported from other modules (`datetime`), or a group name. |
| `@group("name")` | Adds an object to a named group, so `@synthdepend("name")` can depend on the whole group. |

`synth_start()` synthesizes every `@synth` object defined since the last call, in definition order, so define
dependencies before the objects that use them. For each object it:

1. asks the model for an implementation (generated code may not `import`; it can only use declared dependencies),
2. runs the doctests, then the unit tests, then the property tests,
3. on any failure, sends the error back to the model and retries, up to `num_tries` attempts,
4. binds the passing implementation in your module in place of the stub.

If an object can't be synthesized, `synth_start()` raises `autosynth.NotSynthesized` and your module is left as
it was before that object's attempts.

Generated code runs in your module's namespace, as if you had written it there. Only run autosynth on
specifications you trust, and review the generated code before relying on it.

## Configuration

Optional. Put an `autosynth.json` in the directory you run from, or pass a path: `synth_start("path/to/config.json")`.

```json
{
    "BASE_NUM_ATTEMPTS": 3,
    "CACHE_FLAG": false,
    "SHOW_GPT_CONTENT": false
}
```

| Setting | Default | Meaning |
|---|---|---|
| `BASE_NUM_ATTEMPTS` | `3` | Attempts per object, unless `@synth(num_tries=...)` overrides it. |
| `CACHE_FLAG` | `false` | Reuse previously validated code from `cache.pys` in the working directory, unless `@synth(cache=...)` overrides it. Entries are keyed on the stub, its specifications and dependencies, so editing any of them triggers a fresh synthesis. |
| `SHOW_GPT_CONTENT` | `false` | Print the prompts and model responses. |
| `ANTHROPIC_API_KEY` | none | Optional API key; prefer the environment variable or `ant auth login`. Don't commit it. |

## Examples and development

```bash
pip install -e ".[dev,examples]"
python -m pytest                              # offline tests; the model is replaced with canned replies
python examples/micros/PBT/gcd.py             # real synthesis (calls the API)
cd examples/financetracker && python graph_balance.py
```

The examples in `examples/` make real API calls. `examples/micros/` has small single-concept examples,
`examples/newExamples/` has multi-class examples (a binary search tree, a team roster), and
`examples/financetracker/` spans two modules.
