# Contributing to AgentFlow Orchestrator

Thank you for your interest in contributing to AgentFlow Orchestrator.

AgentFlow is an open source project focused on building reliable,
transparent, and extensible AI agent orchestration workflows.

## Ways to Contribute

* Report bugs and unexpected behavior.
* Suggest new features and improvements.
* Improve documentation and examples.
* Add or improve automated tests.
* Develop provider integrations.
* Improve orchestration and execution reliability.
* Review existing code and pull requests.

## Getting Started

1. Fork the repository.
2. Clone your fork.
3. Create a Python virtual environment.
4. Install the project in editable mode.
5. Run the existing tests before making changes.

```bash
git clone https://github.com/YOUR_USERNAME/agentflow-orchestrator.git
cd agentflow-orchestrator
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
```

## Creating a Contribution

Create a dedicated branch for your changes.

```bash
git checkout -b feature/your-feature-name
```

Keep changes focused and relevant to the proposed improvement.

## Development Guidelines

* Use Python 3.10 or newer.
* Follow PEP 8 coding conventions.
* Include type hints where appropriate.
* Write clear and maintainable code.
* Preserve backward compatibility where possible.
* Avoid unnecessary dependencies.
* Include tests for new functionality.
* Update documentation when behavior changes.
* Never commit API keys, credentials, or sensitive information.

## Testing

Run the complete test suite before submitting changes.

```bash
python -m unittest discover -s tests -v
```

Provider integrations should include mocked tests so contributors
can run the test suite without paid API access.

## Reporting Bugs

When reporting a bug, include:

* A clear description of the issue.
* Steps to reproduce the behavior.
* Expected and actual results.
* Python version and operating system.
* Relevant error messages or logs.

Remove sensitive information before sharing logs.

## Suggesting Features

Open a GitHub issue describing:

* The problem you are trying to solve.
* Your proposed improvement.
* Potential use cases.
* Alternative approaches, if applicable.

Review ROADMAP.md before proposing major architectural changes.

## Submitting Pull Requests

1. Ensure all relevant tests pass.
2. Commit your changes with a descriptive message.
3. Push your branch to your fork.
4. Open a pull request against the main branch.
5. Describe the changes, motivation, and testing performed.

Pull requests are subject to review before merging.

## Security

Do not disclose sensitive security vulnerabilities through
public GitHub issues.

Never include credentials or confidential information in
issues, discussions, commits, or pull requests.

## License

By contributing to AgentFlow Orchestrator, you agree that
your contributions will be licensed under the project's
MIT License.

Thank you for helping improve AgentFlow Orchestrator.
