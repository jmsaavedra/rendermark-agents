# RenderMark Agents

Public agent setup for [RenderMark](https://rendermark.app): hosted MCP, local MCP, CLI fallback, an Agent Skill, and a Codex plugin wrapper for agents that need to render, export, publish, sync, or share Markdown documents.

RenderMark turns Markdown into polished PDFs, DOCX files, Google Docs, HTML pages, live previews, images, slides, diffs, and hosted share links. This repo is the public install and orientation point for AI agents and MCP clients.

This repository intentionally contains only public agent-facing assets. The RenderMark application source, API internals, database schema, billing, deployment, and customer data are not included here.

## What Is Included

- `skills/rendermark`: direct-install Agent Skill for Codex and compatible skill runtimes.
- `plugins/rendermark`: Codex plugin wrapper that bundles the RenderMark skill.
- `.agents/plugins/marketplace.json`: repo marketplace entry for Codex plugin installation.
- Setup references for RenderMark MCP, CLI fallback, ChatGPT, Codex, Claude connectors, Claude Code, Claude Desktop, Cursor, and other MCP clients.

## Quick Start

Pick the integration path that matches your agent:

| Client or agent | Recommended setup |
|---|---|
| ChatGPT desktop, Codex IDE, Codex CLI | Use the hosted Streamable HTTP MCP endpoint: `https://mcp.rendermark.app/mcp` |
| ChatGPT web MCP apps | Use the hosted MCP endpoint with OAuth scope `mcp:tools` |
| Claude custom connectors | Add `https://mcp.rendermark.app/mcp` as a remote connector |
| Claude Code or Cursor local workflows | Use `npx -y @rendermark/mcp-server@latest` over stdio |
| Codex skills | Install `skills/rendermark` from this repo |
| Codex plugin marketplace | Add this repo as a plugin marketplace and install `RenderMark` |

## What Agents Can Do

Hosted remote MCP exposes remote-safe document tools:

- Render and validate Markdown.
- Publish Markdown to RenderMark and create shareable links.
- Create temporary live previews.
- Read, update, list, share, and delete RenderMark documents.
- Sync Markdown from GitHub.

The local MCP package and CLI add local-only capabilities:

- Export Markdown to PDF, DOCX, or HTML files on disk.
- Batch export multiple Markdown files.
- Render PNG/JPEG image previews.
- Generate visual diffs.
- Publish to Google Docs with local OAuth credentials.
- Run local setup helpers and MCP prompts.

## Hosted MCP Endpoint

For remote MCP clients, use:

```text
https://mcp.rendermark.app/mcp
```

The endpoint supports OAuth metadata and RenderMark API keys. Keep API keys out of repository files, shell history, screenshots, and issue comments.

Codex CLI with OAuth:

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

Claude Code can also connect to the hosted endpoint:

```bash
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp
```

Claude Code with an API key:

```bash
read -s RENDERMARK_API_KEY
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp --header="Authorization: Bearer $RENDERMARK_API_KEY"
unset RENDERMARK_API_KEY
```

## Install The Agent Skill In Codex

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

## Install The Codex Plugin Wrapper

Add this repository as a Codex plugin marketplace:

```bash
codex plugin marketplace add jmsaavedra/rendermark-agents
```

Then open the plugin directory in Codex:

```text
/plugins
```

Install the `RenderMark` plugin from the `RenderMark Agents` marketplace.

## Local MCP Server

Use the local MCP server when an agent needs filesystem exports, image rendering, batch export, Google Docs publishing, or local credential setup.

Generic MCP stdio config:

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
