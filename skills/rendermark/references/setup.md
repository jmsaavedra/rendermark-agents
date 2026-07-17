# RenderMark Agent Setup

## MCP Server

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

## Claude Remote Connector

Claude custom connectors use remote MCP servers. Add the RenderMark connector in Claude with:

```text
Name: RenderMark
URL: https://mcp.rendermark.app/mcp
```

The URL must point to a live, public remote MCP deployment because Claude connects to it from Anthropic's cloud, not from the user's local machine. Claude's custom connector UI is OAuth-oriented; for API-key-only auth, use Claude Code headers or make the remote connector handle RenderMark API-key registration without storing keys in this repository.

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
