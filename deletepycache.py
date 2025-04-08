import os
import shutil
import sys

def delete_pycache_dirs():
    exit_code = 0
    try:
        for root, dirs, files in os.walk("."):
            for dir in dirs:
                if dir == "__pycache__":
                    full_path = os.path.join(root, dir)
                    print(f"Deleting {full_path}")
                    shutil.rmtree(full_path)
    except Exception as e:
        print(f"Error: {e}")
        exit_code = 1

    sys.exit(exit_code)