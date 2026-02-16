# Kilo Gateway SOTA Free Models Skill

A Python skill for querying state-of-the-art (SOTA) free models from the Kilo Gateway API. Built with modern Python tooling using `uv` for fast dependency management.

## Features

- 🚀 Query free SOTA models from Kilo Gateway API
- 🔍 Filter by context length, capabilities, and task type
- 🎯 Get model recommendations for specific tasks (coding, reasoning, chat, agents)
- 📊 Multiple output formats (pretty print, JSON)
- ⚡ Fast execution with `uv` package manager
- 🧪 Comprehensive test suite

## Quick Start

### Installation

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Run directly (uv handles dependencies automatically)
uv run kilo_free_models_skill.py
```

### Basic Usage

```bash
# List SOTA free models
uv run kilo_free_models_skill.py

# Show all free models (not just SOTA)
uv run kilo_free_models_skill.py --all

# Get detailed information
uv run kilo_free_models_skill.py --detailed

# Output as JSON
uv run kilo_free_models_skill.py --json

# Get model recommendation for coding
uv run kilo_free_models_skill.py --task coding

# Filter by minimum context length
uv run kilo_free_models_skill.py --min-context 200000
```

### Using Makefile

```bash
# Show available commands
make help

# List SOTA models
make list

# Get coding model recommendation
make coding

# Run tests
make test

# Show models with 200K+ context
make high-context
```

## Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--all` | Show all free models (not just SOTA) | False |
| `--detailed` | Show detailed information | False |
| `--json` | Output as JSON | False |
| `--task <type>` | Recommend model for task (coding/reasoning/chat/agent) | None |
| `--min-context <num>` | Minimum context length filter | 100000 |
| `--token <token>` | Custom auth token | anonymous |

## Task Recommendations

Get the best model for specific tasks:

```bash
# Best model for coding
make coding
# or
uv run kilo_free_models_skill.py --task coding

# Best model for reasoning
make reasoning

# Best model for agents
make agent

# Best model for chat
make chat
```

## Python API

Use as a Python module:

```python
from kilo_free_models_skill import get_kilo_free_models, get_model_by_task

# Get all SOTA free models
models = get_kilo_free_models()

# Get model recommendation for coding
coding_model = get_model_by_task(models, "coding")
print(f"Best coding model: {coding_model['id']}")

# Filter by context length
high_context_models = get_kilo_free_models(min_context=200000)

# Get all free models (not just SOTA)
all_models = get_kilo_free_models(filter_sota=False)
```

## Model Capabilities

Models are filtered and tagged with capabilities:

- 🔧 **Tools**: Supports function calling
- 🧠 **Reasoning**: Advanced reasoning capabilities
- **Context Length**: Token limit for input/output

## Testing

```bash
# Run test suite
make test
# or
uv run test_skill.py
```

Tests verify:
- Basic SOTA model retrieval
- All free models listing
- Task-based recommendations
- High-context model filtering

## Project Structure

```
.
├── kilo_free_models_skill.py  # Main skill implementation
├── test_skill.py              # Test suite
├── compact_skill.py           # Compact version
├── pyproject.toml             # Project configuration
├── Makefile                   # Convenience commands
├── kilo_models.sh             # Bash wrapper
├── mcp_server_config.json     # MCP integration config
└── README.md                  # This file
```

## Integration

### Claude Desktop (Claude Code)

✅ **Fully Configured and Tested**

The skill is installed and configured for Claude Desktop with MCP support.

**Configuration:** `/Users/snusik/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "kilo-gateway-models": {
      "command": "uv",
      "args": ["run", "/path/to/kilo_free_models_skill.py"]
    }
  }
}
```

**Usage in Claude Desktop:**
1. Restart Claude Desktop
2. Ask: "List available MCP servers"
3. Use: "Get SOTA free models from Kilo Gateway"

### Codex

✅ **Configuration Created**

**Configuration:** `/Users/snusik/Library/Application Support/Codex/mcp_config.json`

If Codex supports MCP, restart the application to load the configuration.

### OpenCode

✅ **Configuration Created**

**Configuration:** `/Users/snusik/Library/Application Support/ai.opencode.desktop/mcp_config.json`

If OpenCode supports MCP, restart the application to load the configuration.

### Alternative Integration Methods

If your AI agent doesn't support MCP, you can still use the skill:

#### Command Line
```bash
# Create alias
alias kilo-models='uv run /path/to/kilo_free_models_skill.py'

# Usage
kilo-models --task coding
```

### Bash Scripts

```bash
# Make executable
chmod +x kilo_models.sh

# Use in scripts
MODEL_ID=$(./kilo_models.sh coding)
echo "Using model: $MODEL_ID"
```

## Requirements

- Python >= 3.8
- uv package manager
- requests library (auto-installed by uv)

## Why uv?

- ⚡ 10-100x faster than pip
- 🔄 Automatic virtual environment management
- 📦 PEP 723 inline script dependencies
- 💾 Smart caching for instant re-runs
- 🔗 Compatible with standard Python tooling

## License

MIT

## Contributing

Contributions welcome! Please ensure tests pass before submitting PRs.

## API Reference

### `get_kilo_free_models()`

Fetch free models from Kilo Gateway API.

**Parameters:**
- `api_url` (str): API endpoint URL
- `auth_token` (str): Authorization token (default: "anonymous")
- `filter_sota` (bool): Filter only SOTA models (default: True)
- `min_context` (int): Minimum context length (default: 100000)

**Returns:** List of model dictionaries

### `get_model_by_task()`

Recommend a model for a specific task.

**Parameters:**
- `models` (List[Dict]): Available models
- `task` (str): Task type ('coding', 'reasoning', 'chat', 'agent')

**Returns:** Recommended model dictionary or None

### `print_models()`

Print models in readable format.

**Parameters:**
- `models` (List[Dict]): Models to print
- `detailed` (bool): Show detailed information (default: False)

## Troubleshooting

### uv not found

```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Add to PATH (if needed)
export PATH="$HOME/.cargo/bin:$PATH"
```

### No models found

Check your internet connection and API availability:

```bash
curl -H "Authorization: Bearer anonymous" https://api.kilo.ai/api/gateway/models
```

### Permission denied

Make scripts executable:

```bash
chmod +x kilo_free_models_skill.py kilo_models.sh
```
