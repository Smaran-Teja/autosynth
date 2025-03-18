run :
	python -m venv .venv
	python -c "import sys; import subprocess; path = input('Enter Path under Examples: '); sys.exit(subprocess.run(['python', '-m', f'synth.examples.{path}']).returncode)"
finance:
	python3 -m venv .venv
	python3 -c "import sys; import subprocess; sys.exit(subprocess.run(['python3', '-m', 'examples.financetracker.finance']).returncode)"