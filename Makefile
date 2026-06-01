.PHONY: all setup example clean help

all: example

setup: ## Crear venv e instalar schemkit en modo editable
	python3 -m venv .venv
	.venv/bin/pip install -e .

example: ## Generar los esquemáticos de ejemplo (examples/schematics/*.svg)
	.venv/bin/python examples/plantinera_monitor.py || python3 examples/plantinera_monitor.py

clean: ## Eliminar SVG generados y caches
	rm -f examples/schematics/*.svg
	rm -rf **/__pycache__ schemkit/__pycache__ *.egg-info

help: ## Mostrar esta ayuda
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'
