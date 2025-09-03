# Makefile for LLM Fine Tuning Project

.PHONY: help install install-dev test lint format clean setup

# Default target
help:
	@echo "Available commands:"
	@echo "  install      - Install production dependencies"
	@echo "  install-dev  - Install development dependencies"
	@echo "  test         - Run tests"
	@echo "  lint         - Run linting checks"
	@echo "  format       - Format code with black"
	@echo "  clean        - Clean build artifacts"
	@echo "  setup        - Initial project setup"

# Install production dependencies
install:
	pip install -r requirements.txt

# Install development dependencies
install-dev:
	pip install -r requirements.txt
	pip install -e .
	pip install pytest black flake8 mypy pre-commit

# Run tests
test:
	pytest tests/ -v

# Run linting checks
lint:
	flake8 src/ tests/
	mypy src/

# Format code
format:
	black src/ tests/
	isort src/ tests/

# Clean build artifacts
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf __pycache__/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

# Initial project setup
setup: install-dev
	pre-commit install
	@echo "Project setup complete!"
	@echo "Run 'make help' to see available commands"

# Create virtual environment
venv:
	python -m venv env
	@echo "Virtual environment created. Activate with:"
	@echo "  source env/bin/activate  # On Unix/macOS"
	@echo "  env\\Scripts\\activate     # On Windows"

# Install package in development mode
dev-install:
	pip install -e .

# Run specific test file
test-file:
	@if [ -z "$(FILE)" ]; then \
		echo "Usage: make test-file FILE=tests/test_file.py"; \
		exit 1; \
	fi
	pytest $(FILE) -v

# Check code coverage
coverage:
	pytest tests/ --cov=src --cov-report=html
	@echo "Coverage report generated in htmlcov/"

# Run security checks
security:
	bandit -r src/
	safety check

# Update dependencies
update-deps:
	pip install --upgrade -r requirements.txt
	pip freeze > requirements.txt

# Create distribution
dist:
	python setup.py sdist bdist_wheel

# Install from distribution
install-dist: dist
	pip install dist/*.whl

