PYTHON ?= python3

.PHONY: install test package clean run finance

install:            ## install autosynth (editable) with dev and example dependencies
	$(PYTHON) -m pip install -e ".[dev,examples]"

test:               ## offline test suite (no API calls)
	$(PYTHON) -m pytest

package:            ## build the wheel and sdist into dist/
	$(PYTHON) -c "import shutil; [shutil.rmtree(d, ignore_errors=True) for d in ('build', 'dist', 'app/autosynth.egg-info')]"
	$(PYTHON) -m build

clean:              ## remove build output, caches and __pycache__ directories
	$(PYTHON) -c "import shutil, pathlib; [shutil.rmtree(d, ignore_errors=True) for d in ('build', 'dist', 'app/autosynth.egg-info', '.hypothesis')]; pathlib.Path('cache.pys').unlink(missing_ok=True); [shutil.rmtree(p) for p in pathlib.Path('.').rglob('__pycache__') if '.venv' not in p.parts]"

run:                ## run an example: make run EXAMPLE=micros/PBT/gcd.py
	$(PYTHON) examples/$(EXAMPLE)

finance:
	$(PYTHON) examples/financetracker/graph_balance.py
