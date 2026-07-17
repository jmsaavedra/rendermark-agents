# RenderMark Agent Setup

## Local MCP Server

Claude Code:

```bash
claude mcp add --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

With an API key:

```bash
claude mcp add --env=RENDERMARK_API_KEY=rm_live_xxx --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

Claude Desktop / Cursor JSON:

```json
{
  "mcpServers": {
    "rendermark": {
      "command": "npx",
      "args": ["-y", "@rendermark/mcp-server@latest"],
      "env": {
        "RENDERMARK_API_KEY": "rm_live_xxx"
      }
    }
  }
}
```

## Remote MCP Endpoint

For clients that support remote MCP over Streamable HTTP, use:

```text
https://mcp.rendermark.app/mcp
```

The endpoint supports OAuth metadata and RenderMark API keys. Keep API keys out of repository files.

Codex CLI:

```bash
codex mcp add rendermark --url https://mcp.rendermark.app/mcp
codex mcp login rendermark --scopes mcp:tools
```

Codex CLI with an API key:

```bash
read -s RENDERMARK_API_KEY
export RENDERMARK_API_KEY
codex mcp add rendermark --url https://mcp.rendermark.app/mcp --bearer-token-env-var RENDERMARK_API_KEY
```

ChatGPT desktop / Codex IDE:

```text
Name: RenderMark
Transport: Streamable HTTP
URL: https://mcp.rendermark.app/mcp
```

ChatGPT web custom MCP app:

```text
Name: RenderMark
URL: https://mcp.rendermark.app/mcp
OAuth scope: mcp:tools
```

Claude custom connector:

```text
Name: RenderMark
URL: https://mcp.rendermark.app/mcp
```

Claude Code can also connect to the same remote MCP URL directly:

```bash
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp
```

With an API key:

```bash
read -s RENDERMARK_API_KEY
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp --header="Authorization: Bearer $RENDERMARK_API_KEY"
unset RENDERMARK_API_KEY
```

## CLI

```bash
npm install -g @rendermark/mcp-server
rendermark export README.md --format pdf --out README.pdf
rendermark publish README.md --json
```

Publishing requires `RENDERMARK_API_KEY` or `~/.rendermark/config.json`.
