.PHONY: validate install link dry-run

validate:
	python3 scripts/validate_setup.py

install:
	./scripts/install_skills.sh --copy

link:
	./scripts/install_skills.sh --link

dry-run:
	./scripts/install_skills.sh --dry-run

