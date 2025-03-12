run :
	python -m venv .venv
	python -c "import sys; import subprocess; path = input('Enter Path under Examples: '); sys.exit(subprocess.run(['python', '-m', f'synth.examples.{path}']).returncode)"
finance:
	python -m venv .venv
	python -c "import sys; import subprocess; sys.exit(subprocess.run(['python', '-m', 'synth.examples.projects.financetracker.finance']).returncode)"