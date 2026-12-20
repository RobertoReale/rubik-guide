PY ?= python3

.PHONY: install pdf html test clean

install:
	$(PY) -m pip install -e ".[dev]"

pdf:
	PYTHONPATH=src $(PY) -m rubikguide --out output

html:
	PYTHONPATH=src $(PY) -m rubikguide --out output --html-only

test:
	$(PY) -m pytest -q

clean:
	rm -rf output/*.html .pytest_cache build *.egg-info src/*.egg-info
	find . -name __pycache__ -type d -exec rm -rf {} +
