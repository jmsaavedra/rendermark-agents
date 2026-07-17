# RenderMark Agents

Agent integrations for [RenderMark](https://rendermark.app): Codex skills, a Codex plugin wrapper, and MCP/CLI setup guidance for agents that need to render, export, publish, or share Markdown documents.

This repository intentionally contains only public agent-facing assets. The RenderMark application, API, database, billing, and deployment internals are not included here.

## What Is Included

- `skills/rendermark`: direct-install Agent Skill for Codex and compatible skill runtimes.
- `plugins/rendermark`: Codex plugin wrapper that bundles the RenderMark skill.
- `.agents/plugins/marketplace.json`: repo marketplace entry for Codex plugin installation.
- Setup references for RenderMark MCP, CLI fallback, Claude connectors, Claude Code, Claude Desktop, Cursor, and other MCP clients.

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

## MCP Server Setup

The skill prefers the RenderMark MCP server when available. Configure MCP with:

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
