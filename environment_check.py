# Verify the local Python environment
import sys
import importlib.util
import shutil

print("Python executable:", sys.executable)
print("Python version:", sys.version.split()[0])

for command in ("git", "jupyter"):
    print(f"{command} available:", shutil.which(command) is not None)

for package in ("notebook", "jupyterlab"):
    print(f"{package} installed:", importlib.util.find_spec(package) is not None)

print("\nIf Jupyter is missing, you can install it with:")
print("python -m pip install jupyter")
print("Then verify with: jupyter --version")
