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


## Scope

This is a prototype, not a production orchestration platform. No built-in model integration, persistence, parallel execution, sandboxing, timeout enforcement, or security guarantees. The example uses deterministic functions and requires no API key. Execution events are available on the Workflow instance after each run; concurrent use of one instance is unsupported.

## Roadmap

Model adapters, retry backoff, structured schemas, durable checkpoints, async execution, and evaluation benchmarks. Contributions and reproducible bug reports are welcome.

## License

MIT. Repository owner should confirm the copyright notice before publishing.
