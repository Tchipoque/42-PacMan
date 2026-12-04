
MYPY_FLAGS = --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

.PHONY: install run debug clean lint lint-strict

C_RESET = \033[0m
C_BLUE = \033[1;34m
C_GREEN = \033[1;32m
C_YELLOW = \033[1;33m
C_RED = \033[1;31m

define msg_info
	@printf "$(C_BLUE)[INFO]$(C_RESET) %s\n" "$(1)"
endef

define msg_ok
	@printf "$(C_GREEN)[OK]$(C_RESET) %s\n" "$(1)"
endef

define msg_warn
	@printf "$(C_YELLOW)[WARN]$(C_RESET) %s\n" "$(1)"
endef

define msg_error
	@printf "$(C_RED)[ERROR]$(C_RESET) %s\n" "$(1)"
endef

define msg_step
	@printf "$(C_BLUE)>>$(C_RESET) %s\n" "$(1)"
endef

install:
	uv sync

run:
	$(call msg_step,Running Pac-Man...)
	@uv run python3 pac-man.py config.json

debug:
	@uv run python3 -m pdb pac-man.py config.json

# Remove cache files
clean:
	$(call msg_warn,Removing temporary and cache files...)
	@rm -rf .mypy_cache
	@find . -type d -name "__pycache__" -exec rm -rf {} +
	$(call msg_ok,Cleanup completed.)

lint:
	$(call msg_step,Running flake8 checks...)
	@uv run python3 -m flake8 . --exclude=.venv
	$(call msg_step,Running mypy checks...)
	@uv run python3 -m mypy . --exclude '.venv' $(MYPY_FLAGS)
	$(call msg_ok,Lint checks passed.)

lint-strict:
	$(call msg_step,Running strict lint checks...)
	@uv run python3 -m flake8 . --exclude=.venv
	@uv run python3 -m mypy . --exclude '.venv' --strict
	$(call msg_ok,Strict lint checks passed.)

