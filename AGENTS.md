# Agent Instructions

This repository contains public RenderMark agent integrations only.

## Keep This Repo Public-Safe

Do not add:

- Private RenderMark application source
- Database schema or migrations
- `.env` files
- API keys or OAuth secrets
- Customer data
- Stripe, auth, deployment, or billing internals

## Expected Contents

Allowed content:

- Agent skills
- Codex plugin manifests
- Marketplace metadata
- MCP setup documentation
- CLI usage documentation
- Safe examples with placeholder credentials

## Validation

When editing `skills/rendermark`, validate the skill if the Codex helper is available:

```bash
python3 /path/to/skill-creator/scripts/quick_validate.py skills/rendermark
```

When editing `plugins/rendermark`, validate the plugin if the Codex helper is available:

```bash
python3 /path/to/plugin-creator/scripts/validate_plugin.py plugins/rendermark
```

Use exact file staging. Do not stage unrelated local files.
