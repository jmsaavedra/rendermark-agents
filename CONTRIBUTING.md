# Contributing

Thanks for improving RenderMark agent integrations.

## Scope

This repository is for public agent-facing assets only:

- Agent skills
- Codex plugin manifests
- Marketplace metadata
- MCP and CLI setup documentation
- Safe examples

Do not contribute private RenderMark app internals, database schema, customer data, secrets, private deployment config, or billing implementation details.

## Development Workflow

1. Fork the repository or create a feature branch.
2. Keep changes scoped to one topic.
3. Validate skills and plugin manifests before opening a pull request.
4. Open a pull request with a clear summary and validation notes.

## Validation

Validate the RenderMark skill:

```bash
python3 /path/to/skill-creator/scripts/quick_validate.py skills/rendermark
```

Validate the plugin:

```bash
python3 /path/to/plugin-creator/scripts/validate_plugin.py plugins/rendermark
```

If you do not have the Codex helper scripts locally, explain what manual checks you performed.

## Pull Request Expectations

Include:

- What changed
- Why it changed
- Which agents or clients are affected
- Validation performed

Avoid broad rewrites, unrelated formatting churn, and changes that make private RenderMark infrastructure assumptions.
