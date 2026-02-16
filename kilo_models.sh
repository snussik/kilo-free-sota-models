#!/bin/bash
# Быстрый доступ к Kilo Gateway моделям (uv version)

case "$1" in
  "list")
    uv run kilo_free_models_skill.py
    ;;
  "list-all")
    uv run kilo_free_models_skill.py --all
    ;;
  "coding")
    uv run kilo_free_models_skill.py --task coding --json | grep -o '"id": "[^"]*"' | head -1 | cut -d'"' -f4
    ;;
  "reasoning")
    uv run kilo_free_models_skill.py --task reasoning --json | grep -o '"id": "[^"]*"' | head -1 | cut -d'"' -f4
    ;;
  "agent")
    uv run kilo_free_models_skill.py --task agent --json | grep -o '"id": "[^"]*"' | head -1 | cut -d'"' -f4
    ;;
  "best")
    uv run kilo_free_models_skill.py --json | grep -o '"id": "[^"]*"' | head -1 | cut -d'"' -f4
    ;;
  "json")
    uv run kilo_free_models_skill.py --json
    ;;
  "detailed")
    uv run kilo_free_models_skill.py --detailed
    ;;
  *)
    echo "Kilo Gateway Free Models Helper (uv)"
    echo ""
    echo "Usage:"
    echo "  $0 list       - Show all SOTA free models"
    echo "  $0 list-all   - Show all free models (not only SOTA)"
    echo "  $0 coding     - Get best model ID for coding"
    echo "  $0 reasoning  - Get best model ID for reasoning"
    echo "  $0 agent      - Get best model ID for agents"
    echo "  $0 best       - Get model with largest context"
    echo "  $0 json       - Output as JSON"
    echo "  $0 detailed   - Show detailed information"
    echo ""
    echo "Examples:"
    echo "  MODEL_ID=\$(./kilo_models.sh coding)"
    echo "  ./kilo_models.sh list | grep giga"
    echo "  ./kilo_models.sh json | jq '.[] | select(.has_tools == true)'"
    echo ""
    echo "Requirements: uv (install: curl -LsSf https://astral.sh/uv/install.sh | sh)"
    ;;
esac
