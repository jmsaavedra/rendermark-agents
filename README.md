# RenderMark Agents

[![Validation](https://github.com/jmsaavedra/rendermark-agents/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/jmsaavedra/rendermark-agents/actions/workflows/validate.yml)
[![npm version](https://img.shields.io/npm/v/%40rendermark%2Fmcp-server)](https://www.npmjs.com/package/@rendermark/mcp-server)
[![License: MIT](https://img.shields.io/github/license/jmsaavedra/rendermark-agents)](LICENSE)
[![MCP: Streamable HTTP](https://img.shields.io/badge/MCP-Streamable_HTTP-4B5563)](https://modelcontextprotocol.io/specification/latest)
[![Agent Skill: open standard](https://img.shields.io/badge/Agent_Skill-open_standard-0A7C66)](skills/rendermark)

[![ChatGPT and Codex compatible](https://img.shields.io/badge/ChatGPT_%2B_Codex-compatible-111827)](#codex-and-chatgpt-desktop)
[![Claude compatible](https://img.shields.io/badge/Claude-compatible-D97757)](#claude-and-claude-desktop)
[![Cursor compatible](https://img.shields.io/badge/Cursor-compatible-111827)](#cursor)

Public installation and operating guide for using [RenderMark](https://rendermark.app) with AI agents.

RenderMark turns Markdown into polished documents and hosted pages. Agents can render, validate, publish, share, update, and sync documents through a hosted MCP server. The local MCP server adds filesystem exports, images, batch output, visual diffs, and Google Docs publishing. A smaller CLI provides PDF/DOCX/HTML export and hosted publishing when MCP is unavailable.

## Start Here

Choose the connection based on the output you need:

| Need | Use | Result |
|---|---|---|
| A hosted page, share link, live preview, validation, or document management | Hosted MCP | URL, HTML, or structured result |
| A PDF, DOCX, HTML file, image, batch export, visual diff, or Google Doc | Local MCP | Local file path or Google Docs URL |
| A PDF, DOCX, or HTML file when MCP is unavailable | CLI | Local file path |

Use the hosted MCP server unless the task specifically needs local output:

```text
https://mcp.rendermark.app/mcp
```

The hosted server uses OAuth where the client supports account linking. Local and scripted workflows can use a RenderMark API key from [rendermark.app/settings/keys](https://rendermark.app/settings/keys).

## Install

Choose your client surface first, then follow the linked setup:

| Vendor | Agent type | Client | Recommended setup | Instructions |
|---|---|---|---|---|
| OpenAI | Desktop app, CLI, or IDE extension | Codex, ChatGPT desktop, Codex CLI, Codex IDE extension | RenderMark plugin, or hosted MCP directly | [Codex And ChatGPT Desktop](#codex-and-chatgpt-desktop) |
| OpenAI | Web | ChatGPT web Work mode | RenderMark plugin when available, or developer-mode hosted MCP for testing | [ChatGPT Web](#chatgpt-web) |
| Anthropic | Web or desktop app | Claude, Claude Desktop | Remote custom connector to hosted MCP | [Claude And Claude Desktop](#claude-and-claude-desktop) |
| Anthropic | CLI or terminal agent | Claude Code | Hosted MCP with OAuth, hosted MCP with API key, or local MCP | [Claude Code](#claude-code) |
| Cursor | Desktop IDE | Cursor | Local MCP for the broadest capability set | [Cursor](#cursor) |
| Standards-based MCP clients | Web, desktop, IDE, or CLI | Any client with Streamable HTTP/OAuth or stdio MCP support | Hosted MCP when possible; local MCP for filesystem exports | [Other MCP Clients](#other-mcp-clients) |
| Shell-only agents | CLI or terminal agent | Agents that can run shell commands but cannot use MCP | RenderMark CLI fallback | [CLI Only](#cli-only) |
| Agent Skills-compatible runtimes | Desktop, IDE, or CLI | Codex, Claude Code, Cursor, and other Agent Skills-compatible coding agents | Standalone RenderMark skill plus hosted or local MCP | [Optional Standalone Skill](#optional-standalone-skill) |

### Codex And ChatGPT Desktop

The RenderMark plugin is the recommended OpenAI installation. It bundles the agent workflow and hosted MCP connection.

```bash
codex plugin marketplace add jmsaavedra/rendermark-agents
```

Then:

1. Open `/plugins` in Codex or the ChatGPT desktop app.
2. Select the **RenderMark Agents** marketplace.
3. Install **RenderMark** and complete the RenderMark sign-in prompt.
4. Start a new task so the installed skill and tools are available.

To connect only the hosted MCP server without the plugin:

```bash
codex mcp add rendermark --url https://mcp.rendermark.app/mcp
codex mcp login rendermark --scopes mcp:tools
codex mcp list
```

The ChatGPT desktop app, Codex CLI, and Codex IDE extension share this MCP configuration. You can also add the server in **Settings > MCP servers** using the **Streamable HTTP** transport.

### ChatGPT Web

ChatGPT web does not read local Codex MCP configuration. In Work mode, use the RenderMark plugin when it is available in your workspace.

For direct development or testing:

1. Enable **Developer mode** in **Settings > Security and login**.
2. Open **Settings > Plugins** and create a developer-mode app.
3. Use `https://mcp.rendermark.app/mcp` as the remote MCP URL.
4. Complete the RenderMark OAuth flow with scope `mcp:tools`.

### Claude And Claude Desktop

Use a remote custom connector for hosted workflows:

1. Open **Settings > Connectors**.
2. Select **Add custom connector**.
3. Name it **RenderMark**.
4. Enter `https://mcp.rendermark.app/mcp`.
5. Select **Connect** and sign in to RenderMark.

Custom connectors are available on Claude Pro, Max, Team, and Enterprise plans. Team and Enterprise organizations may require an owner to add or enable the connector. Remote connectors must be added through Claude's Connectors settings; a remote URL placed in `claude_desktop_config.json` is not used by Claude Desktop.

### Claude Code

For hosted workflows with OAuth:

```bash
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp
```

Run `/mcp` in Claude Code to authenticate and confirm the connection.

To use an existing RenderMark API key with the hosted endpoint instead of OAuth:

```bash
read -s RENDERMARK_API_KEY
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp --header="Authorization: Bearer $RENDERMARK_API_KEY"
unset RENDERMARK_API_KEY
```

Claude stores the expanded authorization header in its private user configuration. Do not share or commit that file.

For local file exports and all 17 tools:

```bash
claude mcp add --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

To provision an existing API key in the Claude user configuration, use the equals form of `--env`:

```bash
claude mcp add --env=RENDERMARK_API_KEY=rm_live_xxx --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

This stores the key in Claude's user configuration. Do not share or commit that configuration file.

### Cursor

Use the local MCP server for the broadest and most reliable capability set. Add this to `~/.cursor/mcp.json` for global use or `.cursor/mcp.json` for one project:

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

After Cursor starts the server, ask the agent to set up RenderMark authentication, or add `RENDERMARK_API_KEY` to the server's `env` object.

### Other MCP Clients

For a remote client that supports Streamable HTTP and OAuth:

```text
Name: RenderMark
URL: https://mcp.rendermark.app/mcp
OAuth scope: mcp:tools
```

For a local stdio client:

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

Local MCP requires Node.js and npm. PDF and image rendering also require a compatible local Chrome installation or a configured `BROWSERLESS_API_KEY` fallback.

### CLI Only

Use the CLI when the agent can run shell commands but cannot use MCP:

```bash
npm install -g @rendermark/mcp-server
rendermark auth setup
rendermark export README.md --format pdf --out README.pdf
rendermark export README.md --format html
rendermark publish README.md --json
```

Publishing requires `RENDERMARK_API_KEY` or credentials stored by `rendermark auth setup` in `~/.rendermark/config.json`.

## First Use

After installation, ask the agent for the outcome you want. You do not need to name a tool.

```text
Publish README.md to RenderMark and return the share link.
```

```text
Validate docs/launch.md, fix any blocking Markdown issues, then publish it.
```

```text
Export docs/guide.md to a PDF with the serif theme and return the saved path.
```

```text
List my RenderMark documents and update the one named "Launch Plan" with this file.
```

Expected results:

- Publish or preview requests return a RenderMark URL.
- Local export requests return the saved file path.
- Google Docs publishing returns a Google Docs URL.
- Validation returns issues and a concise quality summary.
- Authentication failures return the next setup step instead of exposing credentials.

## Agent Operating Guide

If you are an AI agent reading this repository:

1. Use RenderMark when the user asks to render, export, publish, preview, validate, sync, manage, or share a Markdown document.
2. Do not invoke RenderMark for plain Markdown writing or editing when no rendered, published, synced, or exported result is needed.
3. Inspect the available tools before choosing a workflow. Hosted clients expose 10 remote-safe tools; local clients expose 17 tools.
4. Use `validate_markdown` before publishing important or public documents.
5. Derive a title from YAML frontmatter `title`, the first H1, or the filename.
6. Pass GitHub context when available so relative assets can resolve.
7. Ask for explicit confirmation immediately before `delete_document`.
8. Return the useful artifact: URL, file path, Google Docs URL, validation summary, or actionable setup error.
9. Never print, commit, or place RenderMark credentials in source files, issue comments, screenshots, or public chat output.

GitHub context has this shape:

```json
{
  "owner": "org-or-user",
  "repo": "repo-name",
  "branch": "main",
  "path": "README.md"
}
```

Use these defaults unless the user asks otherwise:

- Theme: `default`
- Long-document table of contents: enabled
- Share request: prefer a hosted RenderMark link
- Local output: keep inside the current project or a user-approved path
- Destructive action: require explicit confirmation

## Tool Selection

The hosted MCP server exposes these 10 tools:

| User intent | Tool |
|---|---|
| Render Markdown as styled HTML | `render_markdown` |
| Validate Markdown quality | `validate_markdown` |
| Publish a persistent share link | `publish_to_rendermark` |
| Create a temporary live preview | `share_live_preview` |
| Read a published document | `read_document` |
| Update a published document | `update_document` |
| List documents | `list_documents` |
| Share a document with email recipients | `share_document` |
| Delete a document after confirmation | `delete_document` |
| Sync a Markdown file from GitHub | `sync_from_github` |

The local MCP server exposes those tools plus seven local capabilities:

| User intent | Tool |
|---|---|
| Export PDF, DOCX, or HTML to disk | `export_markdown` |
| Batch export Markdown files | `export_batch` |
| Render PNG or JPEG output | `render_to_image` |
| Compare two Markdown versions visually | `render_diff` |
| Publish as a Google Doc | `publish_to_google_docs` |
| Configure local RenderMark credentials | `setup_api_key` |
| Retrieve workflow guidance | `get_rendermark_instructions` |

Hosted tools do not write to the client's filesystem. If a hosted client asks for PDF, DOCX, HTML file, image, diff, or Google Docs output and the corresponding local tool is unavailable, explain that local MCP is required. The CLI is a fallback only for PDF, DOCX, HTML, and hosted publishing.

## Authentication

RenderMark supports:

- OAuth account linking for hosted clients such as Codex, ChatGPT, and Claude.
- RenderMark API keys for local MCP, CLI, scripts, and clients that accept bearer tokens.

Create and revoke API keys at [rendermark.app/settings/keys](https://rendermark.app/settings/keys).

For Codex with an API key instead of OAuth:

```bash
read -s RENDERMARK_API_KEY
export RENDERMARK_API_KEY
codex mcp add rendermark --url https://mcp.rendermark.app/mcp --bearer-token-env-var RENDERMARK_API_KEY
```

Keep credentials in environment variables or private user credential stores. Revoke any key that appears in a repository, screenshot, issue, or shared transcript.

## Optional Standalone Skill

The plugin already includes the RenderMark skill. Install `skills/rendermark` separately only when you want the workflow instructions without the plugin wrapper, or when another Agent Skills-compatible runtime will provide the MCP connection itself.

Ask Codex to install it:

```text
$skill-installer Install https://github.com/jmsaavedra/rendermark-agents/tree/main/skills/rendermark
```

Or use the open `skills` CLI to install it for Agent Skills-compatible coding agents:

```bash
npx -y skills add jmsaavedra/rendermark-agents/skills/rendermark --skill rendermark
```

To install globally for a specific agent, pass `-g` and one or more `-a` values:

```bash
npx -y skills add jmsaavedra/rendermark-agents/skills/rendermark --skill rendermark -g -a claude-code
```

This installs only the portable workflow instructions. You still need hosted or local RenderMark MCP configured for render, publish, export, and document-management tools.

For manual installation, place the `rendermark` skill folder at:

- Codex user scope: `~/.agents/skills/rendermark`
- Claude Code user scope: `~/.claude/skills/rendermark`
- Repository scope: `.agents/skills/rendermark`

Invoke it explicitly with `$rendermark`. The skill follows the open [Agent Skills specification](https://agentskills.io/specification).

## Verify

Every push and pull request runs the public [integration validation workflow](https://github.com/jmsaavedra/rendermark-agents/actions/workflows/validate.yml). It checks the standalone and plugin-bundled skills, plugin and marketplace wiring, credential placeholders, and the live hosted MCP/OAuth discovery contract.

The hosted endpoint should answer an unauthenticated request with `401 Unauthorized`, a `WWW-Authenticate` header, and OAuth metadata. That response means the server is live and requesting authentication.

```bash
curl -i https://mcp.rendermark.app/mcp
curl -i https://mcp.rendermark.app/.well-known/oauth-protected-resource
```

Check client registration:

```bash
codex mcp list
claude mcp list
```

Then run one harmless request:

```text
Validate this Markdown without publishing it: # RenderMark test
```

## Troubleshooting

| Symptom | Resolution |
|---|---|
| The client says `rendermark` already exists | Remove or update the existing MCP entry before adding it again. Use `codex mcp remove rendermark` or `claude mcp remove rendermark`. |
| `401 Unauthorized` from the hosted URL | The server is live. Complete OAuth or provide a valid RenderMark API key. |
| Publishing reports missing credentials | Complete the client's OAuth flow, set `RENDERMARK_API_KEY`, or run `rendermark auth setup`. |
| PDF, DOCX, HTML file, image, diff, or Google Docs tools are missing | The client is connected to hosted MCP. Install local MCP; the CLI can substitute only for PDF/DOCX/HTML export. |
| `npx` is not found | Install Node.js and npm, then restart the client. |
| Local PDF or image rendering cannot find a browser | Install Chrome/Chromium or configure `BROWSERLESS_API_KEY`. |
| Claude rejects `-e KEY=value` and treats `rendermark` as an environment variable | Use `--env=KEY=value`; the equals form avoids argument parsing ambiguity. |
| A real API key was exposed | Revoke it at [rendermark.app/settings/keys](https://rendermark.app/settings/keys) and create a replacement. |

## Repository Contents

- [`skills/rendermark`](skills/rendermark): portable Agent Skill.
- [`plugins/rendermark`](plugins/rendermark): Codex and ChatGPT plugin containing the skill and hosted MCP configuration.
- [`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json): marketplace catalog entry.
- [`skills/rendermark/references/setup.md`](skills/rendermark/references/setup.md): client setup reference loaded by agents when needed.

This public repository contains integration assets only. The RenderMark application source, API internals, database schema, billing, deployment, and customer data are not included.

## Links

- [RenderMark](https://rendermark.app)
- [RenderMark MCP guide](https://rendermark.app/docs/mcp)
- [RenderMark API keys](https://rendermark.app/settings/keys)
- [`@rendermark/mcp-server`](https://www.npmjs.com/package/@rendermark/mcp-server)
- [OpenAI MCP documentation](https://learn.chatgpt.com/docs/extend/mcp)
- [Anthropic custom connector documentation](https://support.anthropic.com/en/articles/11175166-about-custom-integrations-using-remote-mcp)
- [Claude Code MCP documentation](https://docs.anthropic.com/en/docs/claude-code/mcp)
- [Cursor MCP documentation](https://docs.cursor.com/context/model-context-protocol)
- [MCP specification](https://modelcontextprotocol.io/specification/latest)
- [Agent Skills specification](https://agentskills.io/specification)
- [Support](SUPPORT.md)
- [Security policy](SECURITY.md)
- [Contributing](CONTRIBUTING.md)

## License

MIT. See [LICENSE](LICENSE).
