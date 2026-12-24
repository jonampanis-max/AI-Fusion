# AI-Fusion

An open-source foundation for a multi-model AI workspace. This initial version routes tasks to configured providers and runs a simple multi-provider workflow.

## Quick start

Requires Python 3.10+. No dependencies are required for the demo.

```sh
python -m ai_fusion demo
python -m unittest discover -s tests
```

The demo uses deterministic mock providers, not real AI models. No API keys or network access are needed.

## Current features

- Provider interface and task-based routing
- Multi-provider workflow with an explicit synthesis step
- Offline demo and unit tests

## Roadmap

- Real local and cloud provider adapters
- Desktop interface and provider settings
- MCP server discovery and tool integration
- Workflow editor, cost tracking and consent controls

## Contributing

Open an issue to discuss a feature or submit a pull request with tests. Never commit credentials or private data. This is an early prototype; planned features are not yet implemented.
