# RenderMark Setup Reference

Use hosted MCP for hosted pages and document management. Use local MCP for PDF, DOCX, HTML file, image, batch, diff, or Google Docs output. The CLI is a fallback for PDF/DOCX/HTML export and hosted publishing only.

## Hosted MCP

```text
https://mcp.rendermark.app/mcp
```

OAuth scope: `mcp:tools`

### Codex And ChatGPT Desktop Plugin

```bash
codex plugin marketplace add jmsaavedra/rendermark-agents
```

Open `/plugins`, select **RenderMark Agents**, install **RenderMark**, complete OAuth, and start a new task.

### Codex Direct MCP

```bash
codex mcp add rendermark --url https://mcp.rendermark.app/mcp
codex mcp login rendermark --scopes mcp:tools
codex mcp list
```

With an API key:

```bash
read -s RENDERMARK_API_KEY
export RENDERMARK_API_KEY
codex mcp add rendermark --url https://mcp.rendermark.app/mcp --bearer-token-env-var RENDERMARK_API_KEY
```

### ChatGPT Web

ChatGPT web does not use local Codex MCP configuration. Use the RenderMark plugin in Work mode. For development, enable Developer mode, create a plugin app, and use the hosted MCP URL with OAuth.

### Claude Custom Connector

In **Settings > Connectors**, add a custom connector:

```text
Name: RenderMark
URL: https://mcp.rendermark.app/mcp
```

Select **Connect** and complete OAuth. Custom connectors require Claude Pro, Max, Team, or Enterprise; organization owners may need to enable them. Add remote connectors through Settings because Claude Desktop does not load remote URLs from `claude_desktop_config.json`.

### Claude Code Remote MCP

```bash
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp
```

Run `/mcp` to authenticate.

With an API key instead of OAuth:

```bash
read -s RENDERMARK_API_KEY
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp --header="Authorization: Bearer $RENDERMARK_API_KEY"
unset RENDERMARK_API_KEY
```

Claude stores the expanded header in its private user configuration. Do not share or commit that file.

## Local MCP

Local MCP requires Node.js and npm.

### Claude Code

```bash
claude mcp add --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

With an API key stored in Claude's private user configuration:

```bash
claude mcp add --env=RENDERMARK_API_KEY=rm_live_xxx --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

### Cursor Or Generic Stdio Client

```json
{
  "mcpServers": {
    "rendermark": {
      "command": "npx",
      "args": ["-y", "@rendermark/mcp-server@latest"]
    }
  }
}
```

Ask the agent to run the `setup_api_key` tool, or add `RENDERMARK_API_KEY` to the private client configuration.

## CLI

```bash
npm install -g @rendermark/mcp-server
rendermark auth setup
rendermark export README.md --format pdf --out README.pdf
rendermark publish README.md --json
```

Publishing requires `RENDERMARK_API_KEY` or `~/.rendermark/config.json`.

## Credential Safety

- Prefer OAuth for hosted clients.
- Use placeholders such as `rm_live_xxx` in documentation and examples.
- Never print or commit real API keys.
- Revoke any exposed key at `https://rendermark.app/settings/keys`.
