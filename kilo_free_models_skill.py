#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.8"
# dependencies = [
#     "requests",
# ]
# ///
"""
Kilo Gateway SOTA Free Models Skill
Получает список доступных бесплатных SOTA моделей из Kilo Gateway API
Запуск: uv run kilo_free_models_skill.py
"""

import requests
import json
import sys
from typing import List, Dict, Optional


def get_kilo_free_models(
    api_url: str = "https://api.kilo.ai/api/gateway/models",
    auth_token: str = "anonymous",
    filter_sota: bool = True,
    min_context: int = 100000
) -> List[Dict]:
    """
    Получает список бесплатных моделей из Kilo Gateway.

    Args:
        api_url: URL эндпоинта API
        auth_token: Токен авторизации (по умолчанию 'anonymous')
        filter_sota: Фильтровать только SOTA модели
        min_context: Минимальная длина контекста для фильтрации

    Returns:
        Список словарей с информацией о моделях
    """
    headers = {
        "Authorization": f"Bearer {auth_token}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.get(api_url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.Timeout:
        print(f"Error: Request timeout after 10 seconds", file=sys.stderr)
        return []
    except requests.exceptions.ConnectionError:
        print(f"Error: Failed to connect to {api_url}", file=sys.stderr)
        return []
    except requests.exceptions.HTTPError as e:
        print(f"Error: HTTP {e.response.status_code} - {e.response.reason}", file=sys.stderr)
        return []
    except requests.exceptions.RequestException as e:
        print(f"Error: Request failed - {e}", file=sys.stderr)
        return []
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON response from API", file=sys.stderr)
        return []
    except Exception as e:
        print(f"Error: Unexpected error - {e}", file=sys.stderr)
        return []

    free_models = []

    if not isinstance(data, dict) or "data" not in data:
        print("Error: Unexpected API response format", file=sys.stderr)
        return []

    # SOTA модели (по ключевым словам в описании)
    sota_keywords = [
        "sota", "state-of-the-art", "frontier", "flagship", 
        "leading", "advanced", "best", "top", "premier"
    ]

    for model in data.get("data", []):
        model_id = model.get("id", "")
        model_name = model.get("name", "")
        pricing = model.get("pricing", {})
        description = model.get("description", "").lower()
        context_length = model.get("context_length", 0)

        # Проверка на бесплатность
        is_free = False
        if ":free" in model_id or "(free)" in model_name.lower():
            is_free = True
        elif pricing:
            try:
                prompt_price = float(pricing.get("prompt", "1"))
                completion_price = float(pricing.get("completion", "1"))
                if prompt_price == 0 and completion_price == 0:
                    is_free = True
            except (ValueError, TypeError):
                pass

        if not is_free:
            continue

        # Фильтр по контексту
        if context_length < min_context:
            continue

        # Фильтр SOTA
        is_sota = False
        if filter_sota:
            # Проверяем ключевые слова в описании
            if any(keyword in description for keyword in sota_keywords):
                is_sota = True
            # Или известные SOTA модели
            elif any(x in model_id.lower() for x in [
                "minimax-m2.5", "glm-5", "giga-potato", "trinity-large",
                "grok-code", "qwen3-coder", "deepseek-r1", "aurora-alpha",
                "step-3.5", "nemotron", "hermes-3-llama"
            ]):
                is_sota = True
        else:
            is_sota = True

        if is_sota:
            # Извлекаем поддерживаемые параметры
            supported_params = model.get("supported_parameters", [])
            has_tools = "tools" in supported_params
            has_reasoning = "reasoning" in supported_params

            free_models.append({
                "id": model_id,
                "name": model_name,
                "context_length": context_length,
                "description": description[:200],
                "has_tools": has_tools,
                "has_reasoning": has_reasoning,
                "supported_parameters": supported_params
            })

    # Сортируем по длине контекста (больше - лучше)
    free_models.sort(key=lambda x: x["context_length"], reverse=True)

    return free_models


def print_models(models: List[Dict], detailed: bool = False) -> None:
    """
    Выводит список моделей в читаемом формате.

    Args:
        models: Список моделей
        detailed: Выводить детальную информацию
    """
    if not models:
        print("No SOTA free models found.")
        return

    print(f"\n{'='*80}")
    print(f"KILO GATEWAY - SOTA FREE MODELS ({len(models)} found)")
    print(f"{'='*80}\n")

    for i, model in enumerate(models, 1):
        print(f"{i}. {model['name']}")
        print(f"   ID: {model['id']}")
        print(f"   Context: {model['context_length']:,} tokens")

        # Capabilities badges
        badges = []
        if model['has_tools']:
            badges.append("🔧 Tools")
        if model['has_reasoning']:
            badges.append("🧠 Reasoning")
        if badges:
            print(f"   Capabilities: {' | '.join(badges)}")

        if detailed:
            print(f"   Description: {model['description'][:150]}...")
            print(f"   Parameters: {', '.join(model['supported_parameters'][:5])}...")

        print()


def get_model_by_task(models: List[Dict], task: str) -> Optional[Dict]:
    """
    Рекомендует модель для конкретной задачи.

    Args:
        models: Список доступных моделей
        task: Тип задачи ('coding', 'reasoning', 'chat', 'agent')

    Returns:
        Рекомендованная модель или None
    """
    task_keywords = {
        "coding": ["code", "swe-bench", "programming", "coder"],
        "reasoning": ["reasoning", "thinking", "r1", "step"],
        "chat": ["chat", "conversation", "instruct"],
        "agent": ["agent", "agentic", "tool", "autonomous"]
    }

    keywords = task_keywords.get(task.lower(), [])

    for model in models:
        model_text = (model["id"] + " " + model["description"]).lower()
        if any(kw in model_text for kw in keywords):
            return model

    # Fallback: возвращаем модель с максимальным контекстом
    return models[0] if models else None


def main():
    """Entry point для uv run"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Get SOTA free models from Kilo Gateway",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                          # List SOTA free models
  %(prog)s --all                    # List all free models
  %(prog)s --task coding            # Recommend model for coding
  %(prog)s --min-context 200000     # Filter by context length
  %(prog)s --json                   # Output as JSON
        """
    )
    parser.add_argument("--all", action="store_true", help="Show all free models (not only SOTA)")
    parser.add_argument("--detailed", action="store_true", help="Show detailed information")
    parser.add_argument("--task", type=str, help="Recommend model for task (coding/reasoning/chat/agent)")
    parser.add_argument("--min-context", type=int, default=100000, help="Minimum context length")
    parser.add_argument("--token", type=str, default="anonymous", help="Auth token")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--version", action="version", version="%(prog)s 0.1.0")

    args = parser.parse_args()

    if not args.json:
        print("Fetching models from Kilo Gateway...", file=sys.stderr)

    models = get_kilo_free_models(
        filter_sota=not args.all,
        min_context=args.min_context,
        auth_token=args.token
    )

    if not models:
        print("No models found matching criteria", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(models, indent=2))
        return

    if args.task:
        recommended = get_model_by_task(models, args.task)
        if recommended:
            print(f"\nRecommended model for '{args.task}':")
            print_models([recommended], detailed=True)
        else:
            print(f"No suitable model found for task: {args.task}", file=sys.stderr)
            sys.exit(1)
    else:
        print_models(models, detailed=args.detailed)


if __name__ == "__main__":
    main()
