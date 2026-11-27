from dataclasses import dataclass
from time import perf_counter
from typing import Callable, Any

@dataclass
class Agent:
    name: str
    run: Callable[[dict], Any]
    validate: Callable[[Any], bool] = lambda value: True
    retries: int = 1
    approve: Callable[[Any], bool] | None = None

class Workflow:
    def __init__(self, agents):
        self.agents = list(agents)
        if len({a.name for a in self.agents}) != len(self.agents):
            raise ValueError('Agent names must be unique')
        if any(a.retries < 0 for a in self.agents):
            raise ValueError('Retries must be nonnegative')
        self.events = []

    def run(self, inputs):
        context = dict(inputs)
        self.events = []
        for agent in self.agents:
            for attempt in range(agent.retries + 1):
                start = perf_counter()
                try:
                    result = agent.run(dict(context))
                    if not agent.validate(result):
                        raise ValueError('Output validation failed')
                except Exception as exc:
                    self.events.append(dict(agent=agent.name, attempt=attempt+1, status='failed', seconds=perf_counter()-start, error=type(exc).__name__))
                    if attempt == agent.retries:
                        raise
                    continue
                if agent.approve is not None and not agent.approve(result):
                    self.events.append(dict(agent=agent.name, attempt=attempt+1, status='rejected', seconds=perf_counter()-start))
                    raise PermissionError('Output rejected')
                context[agent.name] = result
                self.events.append(dict(agent=agent.name, attempt=attempt+1, status='success', seconds=perf_counter()-start))
                break
        return context
