PYTHON ?= .venv/bin/python

.PHONY: test progress

test:
	$(PYTHON) -m pytest

progress:
	$(PYTHON) scripts/progress.py
