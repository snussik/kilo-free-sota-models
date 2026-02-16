#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["requests>=2.31.0"]
# ///
"""
Kilo Gateway MCP Server
Simple stdio-based MCP server for querying SOTA free models
"""

import json
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from kilo_free_models_skill import get_kilo_free_models, get_model_by_task


def send_response(request_id, result):
    """Send JSON-RPC response."""
    response = {
        "jsonrpc": "2.0",
        "id": request_id,
        "result": result
    }
    print(json.dumps(response), flush=True)


def send_error(request_id, code, message):
    """Send JSON-RPC error."""
    response = {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {
            "code": code,
            "message": message
        }
    }
    print(json.dumps(response), flush=True)


def handle_initialize(request_id, params):
    """Handle initialize request."""
    result = {
        "protocolVersion": "2024-11-05",
        "capabilities": {
            "tools": {}
        },
        "serverInfo": {
            "name": "kilo-gateway-models",
            "version": "0.1.0"
        }
    }
    send_response(request_id, result)


def handle_list_tools(request_id, params):
    """Handle tools/list request."""
    result = {
        "tools": [
            {
                "name": "get_sota_models",
                "description": "Get list of SOTA free models from Kilo Gateway API. Returns top models sorted by context length.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "filter_sota": {
                            "type": "boolean",
                            "description": "Filter only SOTA models (default: true)"
                        },
                        "min_context": {
                            "type": "integer",
                            "description": "Minimum context length in tokens (default: 100000)"
                        }
                    }
                }
            },
            {
                "name": "recommend_model",
                "description": "Recommend the best model for a specific task type",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "task": {
                            "type": "string",
                            "description": "Task type",
                            "enum": ["coding", "reasoning", "chat", "agent"]
                        },
                        "min_context": {
                            "type": "integer",
                            "description": "Minimum context length (default: 100000)"
                        }
                    },
                    "required": ["task"]
                }
            },
            {
                "name": "get_high_context_models",
                "description": "Get models with high context length (200K+ tokens)",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "min_context": {
                            "type": "integer",
                            "description": "Minimum context length (default: 200000)"
                        }
                    }
                }
            }
        ]
    }
    send_response(request_id, result)


def handle_call_tool(request_id, params):
    """Handle tools/call request."""
    name = params.get("name")
    arguments = params.get("arguments", {})

    try:
        if name == "get_sota_models":
            filter_sota = arguments.get("filter_sota", True)
            min_context = arguments.get("min_context", 100000)

            models = get_kilo_free_models(
                filter_sota=filter_sota,
                min_context=min_context
            )

            if not models:
                text = "No SOTA free models found matching criteria."
            else:
                text = f"Found {len(models)} SOTA free models:\n\n"
                for i, model in enumerate(models[:10], 1):
                    text += f"{i}. {model['name']}\n"
                    text += f"   ID: {model['id']}\n"
                    text += f"   Context: {model['context_length']:,} tokens\n"

                    badges = []
                    if model.get('has_tools'):
                        badges.append("🔧 Tools")
                    if model.get('has_reasoning'):
                        badges.append("🧠 Reasoning")
                    if badges:
                        text += f"   Capabilities: {' | '.join(badges)}\n"
                    text += "\n"

            result = {
                "content": [{"type": "text", "text": text}]
            }
            send_response(request_id, result)

        elif name == "recommend_model":
            task = arguments.get("task")
            min_context = arguments.get("min_context", 100000)

            models = get_kilo_free_models(min_context=min_context)
            recommended = get_model_by_task(models, task)

            if not recommended:
                text = f"No suitable model found for task: {task}"
            else:
                text = f"Recommended model for '{task}':\n\n"
                text += f"Name: {recommended['name']}\n"
                text += f"ID: {recommended['id']}\n"
                text += f"Context: {recommended['context_length']:,} tokens\n"

                badges = []
                if recommended.get('has_tools'):
                    badges.append("🔧 Tools")
                if recommended.get('has_reasoning'):
                    badges.append("🧠 Reasoning")
                if badges:
                    text += f"Capabilities: {' | '.join(badges)}\n"

                text += f"\nDescription: {recommended.get('description', '')[:200]}...\n"

            result = {
                "content": [{"type": "text", "text": text}]
            }
            send_response(request_id, result)

        elif name == "get_high_context_models":
            min_context = arguments.get("min_context", 200000)

            models = get_kilo_free_models(min_context=min_context)

            if not models:
                text = f"No models found with {min_context:,}+ context length."
            else:
                text = f"Found {len(models)} models with {min_context:,}+ context:\n\n"
                for i, model in enumerate(models[:10], 1):
                    text += f"{i}. {model['name']}\n"
                    text += f"   ID: {model['id']}\n"
                    text += f"   Context: {model['context_length']:,} tokens\n\n"

            result = {
                "content": [{"type": "text", "text": text}]
            }
            send_response(request_id, result)

        else:
            send_error(request_id, -32601, f"Unknown tool: {name}")

    except Exception as e:
        send_error(request_id, -32603, f"Error: {str(e)}")


def main():
    """Main MCP server loop."""
    # Redirect stderr to avoid interfering with stdio protocol
    sys.stderr = open(os.devnull, 'w')

    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break

            request = json.loads(line.strip())
            request_id = request.get("id")
            method = request.get("method")
            params = request.get("params", {})

            if method == "initialize":
                handle_initialize(request_id, params)
            elif method == "tools/list":
                handle_list_tools(request_id, params)
            elif method == "tools/call":
                handle_call_tool(request_id, params)
            else:
                send_error(request_id, -32601, f"Method not found: {method}")

        except json.JSONDecodeError:
            continue
        except Exception as e:
            if 'request_id' in locals():
                send_error(request_id, -32603, str(e))


if __name__ == "__main__":
    main()
