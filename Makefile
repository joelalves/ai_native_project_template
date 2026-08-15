.PHONY: validate eval-smoke
validate:
	python3 scripts/validate_project.py
eval-smoke:
	python3 scripts/eval_smoke.py
