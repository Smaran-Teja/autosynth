run:
	python3 -c "import sys; import subprocess; path = input('Enter Path under Examples: '); sys.exit(subprocess.run(['python3', f'examples/{path}']).returncode)"

finance:
	python3 -c "import sys; import subprocess; sys.exit(subprocess.run(['python3', 'examples/financetracker/graph_balance.py']).returncode)"

clean:
	rm -f "cache.pys"
	rm -rf ".venv"
	find . -type d -name "__pycache__" -delete

package: 
	make clean
	rm -rf "build"
	rm -rf "dist"
	rm -rf "app/autosynth.egg-info"
	python3 setup.py bdist_wheel sdist
	pip install .

fullFinance:
	python3 setup.py bdist_wheel sdist
	pip install .
	python3 -m venv .venv
	python3 -c "import sys; import subprocess; sys.exit(subprocess.run(['python3', 'examples/financetracker/graph_balance.py']).returncode)"
