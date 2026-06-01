.PHONY: install lint test run clean

install:
	pip install -r requirements.txt

lint:
	ruff check .

test:
	pytest -q

run:
	@echo "Define the default reproducibility entrypoint here."

clean:
	python -c "import pathlib, shutil; targets = ['.pytest_cache', '.ruff_cache', '.mypy_cache', '__pycache__', '.ipynb_checkpoints']; [shutil.rmtree(p, ignore_errors=True) for p in targets]; [shutil.rmtree(p, ignore_errors=True) for p in pathlib.Path('.').rglob('__pycache__')]"
