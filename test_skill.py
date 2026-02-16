#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.8"
# dependencies = ["requests"]
# ///
"""Тест skill на получение моделей (uv version)"""

from kilo_free_models_skill import get_kilo_free_models, get_model_by_task, print_models

def test_basic():
    print("\n=== Test 1: Basic SOTA models ===")
    models = get_kilo_free_models(filter_sota=True, min_context=100000)
    assert len(models) > 0, "No models found"
    print(f"✅ Found {len(models)} SOTA models")
    print_models(models[:3])

def test_all_free():
    print("\n=== Test 2: All free models ===")
    models = get_kilo_free_models(filter_sota=False, min_context=0)
    assert len(models) > 20, f"Expected >20 models, got {len(models)}"
    print(f"✅ Found {len(models)} free models")

def test_task_recommendation():
    print("\n=== Test 3: Task recommendations ===")
    models = get_kilo_free_models()

    for task in ["coding", "reasoning", "agent"]:
        model = get_model_by_task(models, task)
        assert model is not None, f"No model for task: {task}"
        print(f"✅ {task}: {model['name']}")

def test_high_context():
    print("\n=== Test 4: High context models (>200K) ===")
    models = get_kilo_free_models(min_context=200000)
    assert len(models) > 0, "No high-context models"
    print(f"✅ Found {len(models)} models with 200K+ context")
    for m in models[:3]:
        print(f"   - {m['name']}: {m['context_length']:,} tokens")

if __name__ == "__main__":
    try:
        test_basic()
        test_all_free()
        test_task_recommendation()
        test_high_context()
        print("\n" + "="*60)
        print("✅ All tests passed!")
        print("="*60)
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        exit(1)
