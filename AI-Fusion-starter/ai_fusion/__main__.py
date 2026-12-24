import argparse
from .core import MockProvider, Router, Task


def main():
    parser = argparse.ArgumentParser(description="AI-Fusion offline prototype")
    parser.add_argument("command", choices=["demo"])
    parser.parse_args()
    router = Router([
        MockProvider("writer", frozenset({"writing"})),
        MockProvider("reviewer", frozenset({"review", "synthesis"})),
    ])
    print(router.workflow([Task("Draft a project introduction", "writing"),
                           Task("Review the introduction", "review")], "synthesis"))


if __name__ == "__main__":
    main()
