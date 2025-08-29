# BLOG_POST_AI/Makefile

APP_NAME = h2l_agent_caller
NETWORK_NAME = localai

.PHONY: clean help build run stop

help:
	clear;
	@echo "================= Usage =================";
	@echo "build                        : Build the Docker image for the app.";
	@echo "run                          : Run the app container.";
	@echo "stop                         : Stop the app container.";
	@echo "clean-pyc                    : Remove python artifacts.";
	@echo "clean-build                  : Remove build artifacts.";
	@echo "clean                        : Stop and remove the container, network, and build artifacts.";
	@echo "ruff_check                   : Run lint check using ruff.";
	@echo "ruff_fix                     : Run lint errors fixing using ruff (pls, use with caution)";
	@echo "ruff_format                  : Run code formatting using ruff (pls, use with caution).";

### APP LOCAL BUILDING AND RUNNING
## Build the Docker image for the app.
build:
	@docker build -t $(APP_NAME) .

## Run the app container.
run: build
	@echo "Starting container..."
	@docker network create $(NETWORK_NAME) || true
	@docker run --rm --name $(APP_NAME) \
		-p 8765:8765 \
		--env-file ./.env \
		--network $(NETWORK_NAME) \
		-v $(shell pwd)/fresh-deck-398410-30fdaa1a0a25.json:/app/fresh-deck-398410-30fdaa1a0a25.json \
		$(APP_NAME)


### CLEANING AND STOPPING
## Stop the app container.
stop:
	@echo "Stopping container..."
	@docker stop $(APP_NAME) || true

## Remove python artifacts.
clean-pyc:
	find . -name '*.pyc' -exec rm -rf {} +
	find . -name '*.pyo' -exec rm -rf {} +

## Remove build artifacts.
clean-build:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info

## Complex cleaning. Clean the folder from build/test related folders and orphans.
clean: clean-build clean-pyc
	@echo "Stopping and removing container..."
	@docker stop $(APP_NAME) || true
	@docker rm $(APP_NAME) || true
	@echo "Removing network..."
	@docker network rm $(NETWORK_NAME) || true
	rm -rf .mypy_cache/
	rm -rf .pytest_cache/
	rm -f .coverage


### LINTERS, OTHER CHECKS AND AUTO FORMATTING
# ... (the rest of your linter commands can stay the same) ...
## Run lint check using ruff.
ruff_check:
	@echo "\033[0;32mLINT CHECK WITH RUFF COMMENCED\033[0m"
	@ruff check || true
	@echo "\033[0;31mLINT CHECK WITH RUFF COMPLETED\033[0m"

## Run lint errors fixing using ruff (pls, use with caution)
ruff_fix:
	@echo "\033[0;32mFIXING WITH RUFF COMMENCED\033[0m"
	@ruff check --fix || true
	@echo "\033[0;31mFIXING WITH RUFF COMPLETED\033[0m"

## Run code formatting using ruff (pls, use with caution)
ruff_format:
	@echo "\033[0;32mFORMATTING WITH RUFF COMMENCED\033[0m"
	@ruff format . --check || true
	@ruff format || true
	@echo "\033[0;31mFORMATTING WITH RUFF COMPLETED. PLS USE make diff TO CHECK CHANGES\033[0m"

## Check all changes in current commit (prefer to use after any authomatic fixes and formatting)
diff:
	@git diff
