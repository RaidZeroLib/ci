"""Code shared by the actions in this repository.

Each action's action.yml puts the repository root on PYTHONPATH, so its script can import from here. A workflow that
uses an action downloads the whole repository at that ref, so this package always matches the action's version.
"""
