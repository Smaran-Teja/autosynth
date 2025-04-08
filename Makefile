run:
	python3 -c "import sys; import subprocess; path = input('Enter Path under Examples: '); sys.exit(subprocess.run(['python3', f'examples/{path}']).returncode)"

finance:
	python3 -c "import sys; import subprocess; sys.exit(subprocess.run(['python3', 'examples/financetracker/graph_balance.py']).returncode)"

clean:
	python3 -c "import os; from deletepycache import *; import shutil; open('cache.pys', 'a'); os.remove('cache.pys');  os.makedirs('.venv', exist_ok=True); shutil.rmtree('.venv'); delete_pycache_dirs()"

package: 
	make clean
	python3 -c "import os; import shutil; os.makedirs('build', exist_ok=True); shutil.rmtree('build');
	python3 -c "import os; import shutil; os.makedirs('dist', exist_ok=True); shutil.rmtree('dist');
	python3 -c "import os; import shutil; os.makedirs('app/autosynth.egg-info', exist_ok=True); shutil.rmtree('app/autosynth.egg-info');
	python3 setup.py bdist_wheel sdist
	pip install .

newPackage: 
	make clean
	python3 -c "import sys; import subprocess; import shutil; shutil.rmtree('build'); shutil.rmtree('dist'); shutil.rmtree('app/autosynth.egg-info'); sys.exit(subprocess.run(['python3', 'setup.py', 'bdist_wheel', 'sdist']).returncode)"
	pip install .

fullFinance:
	python3 setup.py bdist_wheel sdist
	pip install .
	python3 -m venv .venv
	python3 -c "import sys; import subprocess; sys.exit(subprocess.run(['python3', 'examples/financetracker/graph_balance.py']).returncode)"
