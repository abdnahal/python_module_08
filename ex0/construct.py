import sys
import os
import site

if __name__ == "__main__":
    is_venv = sys.prefix != sys.base_prefix
    if is_venv:
        status = "Welcome to the construct"
        env = os.environ.get("VIRTUAL_ENV")
    else:
        status = "You're still plugged in"
        env = "None detected"

    print(f"MATRIX STATUS: {status}\n")

    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {os.path.basename(env) if is_venv else env}")
    if is_venv:
        print(f"Environment Path: {env}\n")
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting")
        print("the global system.\n")
        print("Package installation path:")
        path = site.getsitepackages()
        print(path[0])
    else:
        print()
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.\n")
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows")
        print("Then run this program again.")
