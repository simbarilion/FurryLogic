.PHONY: lint format test run

lint:
	ruff check .

format:
	ruff format .
	ruff check . --fix

test:
	pytest

run:
	uvicorn app.main:app --reload