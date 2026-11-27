
import os
import json

from agentflow import Agent, Workflow
from agentflow.providers.anthropic import create_claude_agent


def validate_output(value):
    return isinstance(value, str) and bool(value.strip())


def main():
    model = os.getenv("ANTHROPIC_MODEL")

    if not model:
        raise ValueError(
            "Set the ANTHROPIC_MODEL environment variable"
        )

    research_agent = Agent(
        name="research",
        run=create_claude_agent(
            model=model,
            system_prompt=(
                "You are a research analyst. Analyze the "
                "requested topic and provide structured findings. "
                "Clearly identify assumptions and uncertainties."
            ),
        ),
        validate=validate_output,
        retries=1,
    )

    review_agent = Agent(
        name="review",
        run=create_claude_agent(
            model=model,
            system_prompt=(
                "You are a critical reviewer. Review the research "
                "findings, identify unsupported claims, missing "
                "information, and opportunities for improvement."
            ),
        ),
        validate=validate_output,
        retries=1,
    )

    summary_agent = Agent(
        name="summary",
        run=create_claude_agent(
            model=model,
            system_prompt=(
                "You are a technical writer. Combine the research "
                "and review findings into a clear, accurate, "
                "and actionable final summary."
            ),
        ),
        validate=validate_output,
        retries=1,
    )

    workflow = Workflow(
        [
            research_agent,
            review_agent,
            summary_agent,
        ]
    )

    results = workflow.run(
        {
            "topic": (
                "Reliable AI agent orchestration "
                "for enterprise applications"
            )
        }
    )

    print("\nFINAL SUMMARY\n")
    print(results["summary"])

    print("\nEXECUTION EVENTS\n")
    print(json.dumps(workflow.events, indent=2))


if __name__ == "__main__":
    main()
