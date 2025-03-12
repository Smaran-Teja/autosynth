# Getting started

1. `python -m venv .venv`; then activate the environment with
   `./.venv/bin/activate` (you have to do the latter every time, or set up shell
   magic to have it happen automatically.)

2. `pip install -r requirements.txt`

3. Add a `.env` file with `OPENAI_API_KEY=<your_API_key>` 

4. Start python with python, and then, e.g., load the micro examples with import synth.examples.micros.fast_sqrt

Alternately, you can run examples like: python -m synth.examples.micros.fast_sqrt

(use "python3" if "python" doesn't work for your version of python)

To run a "larger" example, use synth.examples.projects.financetracker.graph_balance