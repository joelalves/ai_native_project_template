.PHONY: validate eval-smoke new-project
validate:
	python3 scripts/validate_project.py
eval-smoke:
	python3 scripts/eval_smoke.py
new-project:
	python3 scripts/create_project.py $(TARGET) --name "$(NAME)"
