.PHONY: serve build visuals lint doctor check clean sync

UV ?= uv
MKDOCS ?= $(UV) run mkdocs

sync:
	$(UV) sync --extra dev

visuals:
	python3 tools/visuals/build_all.py

build: visuals
	$(MKDOCS) build --strict

serve:
	$(MKDOCS) serve --dev-addr 0.0.0.0:8000

lint:
	python3 tools/check_svg.py
	python3 tools/check_content.py
	python3 -m compileall -q labs capstone tools

doctor:
	@python3 tools/doctor.py

check: lint
	$(MKDOCS) build --strict

clean:
	rm -rf site
