# Empty on purpose: its presence at the repo root is what makes pytest add
# this directory to sys.path, so `from app import ...` in tests/ resolves
# regardless of whether pytest is invoked as `pytest` or `python -m pytest`.
