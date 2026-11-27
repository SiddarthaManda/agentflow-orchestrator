from agentflow import Agent, Workflow
workflow = Workflow([
    Agent('extract', lambda c: c['text'].split()),
    Agent('summarize', lambda c: {'words': len(c['extract'])}, lambda v: v['words'] > 0),
])
print(workflow.run({'text': 'Reliable agent workflows'}))
print(workflow.events)
