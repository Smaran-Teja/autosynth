run :
	python3 -m venv .venv
	python3 -c "import sys; import subprocess; path = input('Enter Path under Examples: '); sys.exit(subprocess.run(['python3', f'examples/{path}']).returncode)"
finance:
	python3 -m venv .venv
	python3 -c "import sys; import subprocess; sys.exit(subprocess.run(['python3', 'examples/financetracker/graph_balance.py']).returncode)"