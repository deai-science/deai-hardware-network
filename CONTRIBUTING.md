# Contributing

Open an issue with a falsifiable acceptance criterion. Cite exact upstream versions and use a scoped PR. Useful first contributions include a synthetic adapter contract, a documented benchmark definition, threat-model review, or improved examples. Report hardware observations only with an approved run record and permission to share its artifacts. Send security findings through the [security policy](SECURITY.md).

## Local validation

Use Python 3.12 or newer from a virtual environment. The validator reads local Git-tracked files, makes no network or hardware requests, and requires no keys.

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate.py
git diff --check
```

Check the Markdown descriptions and diagrams in the PR preview. CI validates checked-in contracts on the public project alone. For externally linked specifications, check the canonical origin, version and status before modifying integration assumptions.
