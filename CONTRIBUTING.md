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

Install the one validation dependency and run the repository-owned checks:

```bash
python3 -m pip install PyYAML==6.0.2
python3 scripts/validate_integrations.py
```

Add `--online` to verify the production MCP endpoint and OAuth discovery metadata:

```bash
python3 scripts/validate_integrations.py --online
```

GitHub Actions runs the online validation for every pull request and every push to `main`.

The Codex authoring helpers provide additional schema checks when available.

Validate the RenderMark skill:

```bash
python3 /path/to/skill-creator/scripts/quick_validate.py skills/rendermark
```

Validate the plugin:

```bash
python3 /path/to/plugin-creator/scripts/validate_plugin.py plugins/rendermark
```

The standalone skill at `skills/rendermark` and the plugin-bundled copy at `plugins/rendermark/skills/rendermark` must remain identical.

## Pull Request Expectations

Include:

- What changed
- Why it changed
- Which agents or clients are affected
- Validation performed

Avoid broad rewrites, unrelated formatting churn, and changes that make private RenderMark infrastructure assumptions.
