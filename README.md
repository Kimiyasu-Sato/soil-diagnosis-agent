# soil-diagnosis-agent (soil-guide)

## Overview
This is a Japanese soil diagnosis guide agent developed for the Kaggle Capstone submission. 
It provides an interactive interface for analyzing soil conditions based on Japanese standards.

**Track**: Agents for Good (Agriculture)

## Data Source
The primary data source for this project is the **Japanese Soil Inventory by NARO** (National Agriculture and Food Research Organization).

## Concepts Used
This project demonstrates several advanced agent development and security concepts:
- **ADK 2.0**: Utilizing the Agent Development Kit for building robust AI agents.
- **Agent Skills**: Extending agent capabilities with specialized skills.
- **CONTEXT.md security rules**: Enforcing project-specific constraints and secure coding practices.
- **STRIDE Threat Modeling**: Analyzing and mitigating security risks systematically.
- **TDD with pytest**: Test-driven development ensuring reliability with unit and integration tests.

## Requirements

Before you begin, ensure you have:
- **uv**: Python package manager - [Install](https://docs.astral.sh/uv/getting-started/installation/)
- **agents-cli**: Agents CLI - Install with `uv tool install google-agents-cli`
- **Google Cloud SDK**: For GCP services - [Install](https://cloud.google.com/sdk/docs/install)

## Quick Start

1. Install `agents-cli` and its skills if not already installed:
```bash
uvx google-agents-cli setup
```

2. Install required packages:
```bash
agents-cli install
```

3. Test the agent with a local web server:
```bash
agents-cli playground
```

## Testing
Run unit and integration tests:
```bash
uv run pytest tests/unit tests/integration
```

## Deployment
```bash
gcloud config set project <your-project-id>
agents-cli deploy
```
