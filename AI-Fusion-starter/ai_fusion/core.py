from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Task:
    prompt: str
    capability: str


class Provider(Protocol):
    name: str
    capabilities: frozenset[str]

    def generate(self, prompt: str) -> str: ...


class Router:
    def __init__(self, providers: list[Provider]):
        self.providers = list(providers)

    def select(self, capability: str) -> Provider:
        for provider in self.providers:
            if capability in provider.capabilities:
                return provider
        raise LookupError(f"No provider supports {capability!r}")

    def run(self, task: Task) -> str:
        return self.select(task.capability).generate(task.prompt)

    def workflow(self, tasks: list[Task], synthesis_capability: str) -> str:
        if not tasks:
            raise ValueError("At least one task is required")
        results = [self.run(task) for task in tasks]
        prompt = "Synthesize these results:\n" + "\n".join(results)
        return self.run(Task(prompt, synthesis_capability))


@dataclass
class MockProvider:
    name: str
    capabilities: frozenset[str]

    def generate(self, prompt: str) -> str:
        return f"[{self.name}] {prompt}"
