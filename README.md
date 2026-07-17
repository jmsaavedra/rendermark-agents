# RenderMark Agents

Agent integrations for [RenderMark](https://rendermark.app): Codex skills, a Codex plugin wrapper, and MCP/CLI setup guidance for agents that need to render, export, publish, or share Markdown documents.

This repository intentionally contains only public agent-facing assets. The RenderMark application, API, database, billing, and deployment internals are not included here.

## What Is Included

- `skills/rendermark`: direct-install Agent Skill for Codex and compatible skill runtimes.
- `plugins/rendermark`: Codex plugin wrapper that bundles the RenderMark skill.
- `.agents/plugins/marketplace.json`: repo marketplace entry for Codex plugin installation.
- Setup references for RenderMark MCP, CLI fallback, ChatGPT, Codex, Claude connectors, Claude Code, Claude Desktop, Cursor, and other MCP clients.

## Install The Skill In Codex

Ask Codex to install the skill from this public repo:

```text
$skill-installer install https://github.com/jmsaavedra/rendermark-agents/tree/main/skills/rendermark
```

Or install it manually into a Codex skill directory and restart Codex:

```bash
mkdir -p ~/.agents/skills
cp -R skills/rendermark ~/.agents/skills/rendermark
```

After installation, invoke it explicitly with:

```text
$rendermark
```

Codex can also invoke it implicitly for tasks such as:

- "Export this Markdown file to PDF."
- "Publish this README as a share link."
- "Render this document as HTML."
- "Set up RenderMark MCP for this agent."

## Install The Codex Plugin

Add this repository as a Codex plugin marketplace:

```bash
codex plugin marketplace add jmsaavedra/rendermark-agents
```

Then open the plugin directory in Codex:

```text
/plugins
```

Install the `RenderMark` plugin from the `RenderMark Agents` marketplace.

## Local MCP Server Setup

The skill prefers the RenderMark MCP server when available. For local MCP clients that use stdio, configure:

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

Claude Code:

```bash
claude mcp add --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

With an API key:

```bash
claude mcp add --env=RENDERMARK_API_KEY=rm_live_xxx --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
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

## CLI Fallback

Agents can use the CLI when MCP tools are not connected:

```bash
npm install -g @rendermark/mcp-server
rendermark export README.md --format pdf --out README.pdf
rendermark publish README.md --json
```

Publishing requires `RENDERMARK_API_KEY` or `~/.rendermark/config.json`.

## Repository Policy

This repository should stay limited to public integration files:

- Skills
- Plugin manifests
- Marketplace metadata
- MCP and CLI setup docs
- Examples that do not contain secrets or private app internals

Do not add RenderMark product source code, database schema, private environment files, customer data, deployment config, or billing internals here.

## License

MIT. See [LICENSE](LICENSE).
