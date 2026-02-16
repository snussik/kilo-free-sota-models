# Kilo Gateway Free Models - Quick Commands (uv version)

.PHONY: install sync test list list-all detailed coding reasoning agent high-context clean help

# Установка uv (если не установлен)
install-uv:
	curl -LsSf https://astral.sh/uv/install.sh | sh

# Синхронизация зависимостей
sync:
	uv sync

# Альтернатива: установка зависимостей без pyproject.toml
install:
	uv pip install requests

test:
	uv run test_skill.py

list:
	uv run kilo_free_models_skill.py

list-all:
	uv run kilo_free_models_skill.py --all

detailed:
	uv run kilo_free_models_skill.py --detailed

json:
	uv run kilo_free_models_skill.py --json

coding:
	uv run kilo_free_models_skill.py --task coding

reasoning:
	uv run kilo_free_models_skill.py --task reasoning

agent:
	uv run kilo_free_models_skill.py --task agent

chat:
	uv run kilo_free_models_skill.py --task chat

high-context:
	uv run kilo_free_models_skill.py --min-context 200000

# Запуск с собственным токеном
auth:
	uv run kilo_free_models_skill.py --token $(TOKEN)

clean:
	rm -rf .venv __pycache__ *.pyc .pytest_cache .ruff_cache
	find . -type d -name __pycache__ -exec rm -rf {} +

help:
	@echo "Kilo Gateway Free Models - Available commands (uv):"
	@echo ""
	@echo "Setup:"
	@echo "  make install-uv   - Install uv package manager"
	@echo "  make sync         - Sync project dependencies"
	@echo "  make install      - Install dependencies manually"
	@echo ""
	@echo "Usage:"
	@echo "  make test         - Run tests"
	@echo "  make list         - Show SOTA free models"
	@echo "  make list-all     - Show all free models"
	@echo "  make json         - Output as JSON"
	@echo "  make detailed     - Show detailed information"
	@echo ""
	@echo "Task recommendations:"
	@echo "  make coding       - Recommend model for coding"
	@echo "  make reasoning    - Recommend model for reasoning"
	@echo "  make agent        - Recommend model for agents"
	@echo "  make chat         - Recommend model for chat"
	@echo ""
	@echo "Filters:"
	@echo "  make high-context - Show models with 200K+ context"
	@echo "  make auth TOKEN=xxx - Use custom auth token"
