# AgentFlow Orchestrator
[![Python CI](https://github.com/SiddarthaManda/agentflow-orchestrator/actions/workflows/ci.yml/badge.svg)](https://github.com/SiddarthaManda/agentflow-orchestrator/actions/workflows/ci.yml)

An early-stage, dependency-free Python runner for sequential agent workflows. Agents are ordinary Python callables, so developers can integrate their preferred model SDK or deterministic functions without changing the runner.

## Quick start

Requires Python 3.10 or newer. From the repository root:

```sh
python -m pip install -e .
python examples/basic.py
python -m unittest discover -s tests -v
```

## Features

Shared context, bounded retries, output validation, optional approval callbacks, and in-memory execution events with duration and status. Approval rejection stops execution. Retries are immediate; use idempotent agents to avoid repeated side effects. Context copies are shallow, so nested mutable objects are shared.
## Architecture

```mermaid
flowchart TD
    A[Input Context] --> B[Workflow Orchestrator]
    B --> C[Agent Execution]
    C --> D{Output Valid?}
    D -->|No| E{Retries Remaining?}
    E -->|Yes| C
    E -->|No| F[Execution Failure]
    D -->|Yes| G{Approval Required?}
    G -->|Yes| H{Approved?}
    H -->|No| I[Execution Rejected]
    H -->|Yes| J[Update Shared Context]
    G -->|No| J
    J --> K{More Agents?}
    K -->|Yes| C
    K -->|No| L[Final Output]
    C -.-> M[Execution Events]
```

The orchestrator executes agents sequentially, maintains shared context, validates outputs, manages bounded retries, and supports optional approval callbacks. Execution events provide visibility into workflow behavior, duration, and status.


## Claude Integration

AgentFlow supports optional integration with Anthropic Claude through a dedicated provider adapter while keeping the core orchestration engine independent of external AI providers.

### Installation

Install AgentFlow with Anthropic support:

```bash
pip install -e ".[anthropic]"
```

### Configuration

Set the required environment variables:

```bash
export ANTHROPIC_API_KEY="your-api-key"
export ANTHROPIC_MODEL="your-model-id"
```

Never commit API credentials to source control.

### Run the Claude Workflow

```bash
python examples/claude_workflow.py
```

The example demonstrates:

- Sequential execution of research, review, and summary agents
- Shared workflow context
- Configurable Claude models and system prompts
- Output validation and bounded retries
- Execution status and performance tracking

### Testing

```bash
python -m unittest discover -s tests -v
```

Provider tests use mocked API responses and do not require API credentials or paid API access.

Live execution requires a valid Anthropic API key, an accessible model, and sufficient API credits. Live API compatibility has not yet been verified.

## Scope

The core engine remains provider independent, with optional Anthropic Claude integration available through a dedicated adapter.

## Roadmap

Model adapters, retry backoff, structured schemas, durable checkpoints, async execution, and evaluation benchmarks. Contributions and reproducible bug reports are welcome.

## License

MIT. Repository owner should confirm the copyright notice before publishing.
