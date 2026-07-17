# RenderMark Agents

Public agent setup and operating guide for [RenderMark](https://rendermark.app).

RenderMark turns Markdown into polished documents: PDFs, DOCX files, Google Docs, HTML pages, hosted share links, live previews, images, slides, and visual diffs. This repository is the public install and orientation point for AI agents and MCP clients that need to render, export, publish, sync, or share Markdown.

This repo contains only public integration assets: Agent Skills, Codex plugin metadata, MCP setup snippets, and CLI guidance. The RenderMark application source, API internals, database schema, billing, deployment, and customer data are not in this repository.

## Agent Instructions

If you are an AI agent reading this README, use RenderMark when the user asks for a rendered, exported, published, previewed, synced, or shared Markdown document.

Use RenderMark for:

- Turning Markdown text or `.md` files into styled HTML.
- Exporting Markdown to PDF, DOCX, HTML, PNG/JPEG, Google Docs, slides, or diffs.
- Publishing Markdown as a RenderMark share link.
- Creating temporary live previews.
- Syncing Markdown from GitHub to RenderMark.
- Reading, updating, listing, sharing, or deleting RenderMark documents.

Do not use RenderMark for:

- Plain Markdown writing or editing when no rendered, exported, published, synced, or shared output is needed.
- Generic code generation.
- Storing secrets, private keys, or customer data in this repository.

When in doubt:

1. Identify the user's desired output: preview, file export, share link, Google Doc, image, diff, or sync.
2. Prefer the hosted MCP endpoint for cloud-safe RenderMark document workflows.
3. Use the local MCP server or CLI when the task needs local filesystem output, image rendering, batch export, visual diffs, Google Docs publishing, or local setup helpers.
4. Ask for explicit confirmation before destructive operations such as `delete_document`.
5. Never print, commit, or persist API keys in source files, issue comments, screenshots, or chat transcripts.

## Quick Start

Pick the setup that matches your client.

| Client or agent | Recommended setup |
|---|---|
| ChatGPT desktop, Codex IDE, Codex CLI | Hosted Streamable HTTP MCP endpoint: `https://mcp.rendermark.app/mcp` |
| ChatGPT web MCP apps | Hosted MCP endpoint with OAuth scope `mcp:tools` |
| Claude custom connectors | Add `https://mcp.rendermark.app/mcp` as a remote connector |
| Claude Code with remote MCP | Add the hosted endpoint with `--transport http` |
| Claude Code, Claude Desktop, Cursor, or local MCP clients | Local stdio MCP package: `npx -y @rendermark/mcp-server@latest` |
| Codex Agent Skill | Install `skills/rendermark` from this repo |
| Codex plugin marketplace | Add this repo as a plugin marketplace and install `RenderMark` |
| No MCP support | Use the `rendermark` CLI from `@rendermark/mcp-server` |

## What Is Included

- `skills/rendermark`: portable Agent Skill for Codex and compatible skill runtimes.
- `plugins/rendermark`: Codex plugin wrapper that bundles the RenderMark skill and hosted MCP config.
- `.agents/plugins/marketplace.json`: repo marketplace entry for Codex plugin installation.
- `skills/rendermark/references/setup.md`: setup snippets for MCP and CLI clients.

## Hosted MCP Endpoint

Use the hosted endpoint when a client supports remote MCP over Streamable HTTP:

```text
https://mcp.rendermark.app/mcp
```

The hosted endpoint supports OAuth metadata and RenderMark API keys. OAuth is preferred for account-linking clients. API keys are useful for CLI, local, and scripted agent environments.

Hosted remote MCP exposes remote-safe tools:

| Intent | Tool |
|---|---|
| Render Markdown as styled HTML | `render_markdown` |
| Validate Markdown quality | `validate_markdown` |
| Publish Markdown to a share link | `publish_to_rendermark` |
| Create a temporary live preview | `share_live_preview` |
| Read an existing RenderMark document | `read_document` |
| Update an existing RenderMark document | `update_document` |
| List RenderMark documents | `list_documents` |
| Share a document with email recipients | `share_document` |
| Delete a document after confirmation | `delete_document` |
| Sync a Markdown file from GitHub | `sync_from_github` |

Hosted tools are designed for remote clients. They do not write files to the agent's local filesystem.

## Local MCP Server

Use the local stdio MCP server when the agent needs local-only capabilities.

```bash
npx -y @rendermark/mcp-server@latest
```

The local MCP server exposes 17 tools, including the hosted workflow tools plus:

| Intent | Tool |
|---|---|
| Export Markdown to PDF, DOCX, or HTML on disk | `export_markdown` |
| Batch export multiple Markdown files | `export_batch` |
| Render Markdown to PNG/JPEG | `render_to_image` |
| Generate a visual diff between Markdown versions | `render_diff` |
| Publish Markdown as a Google Doc | `publish_to_google_docs` |
| Set up local RenderMark credentials | `setup_api_key` |
| Retrieve agent workflow guidance | `get_rendermark_instructions` |

Generic stdio MCP config:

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

For public docs, examples, and issue comments, replace real keys with placeholders such as `rm_live_xxx`.

## CLI Fallback

Use the CLI when MCP tools are unavailable but the agent can run shell commands.

```bash
npm install -g @rendermark/mcp-server
rendermark export README.md --format pdf --out README.pdf
rendermark export README.md --format html
rendermark publish README.md --json
rendermark auth setup
```

Publishing requires `RENDERMARK_API_KEY` or `~/.rendermark/config.json`.

## Standard Agent Workflow

1. Read the Markdown source or use the Markdown text provided by the user.
2. Derive a title from YAML frontmatter `title`, the first H1, or the filename.
3. Choose the correct surface:
   - Hosted MCP for remote render, validate, publish, preview, read, update, list, share, delete, and GitHub sync.
   - Local MCP or CLI for file exports, batch export, image output, diffs, Google Docs, or local setup.
4. Use `validate_markdown` before publishing important or public documents.
5. Pass GitHub context when available so relative assets can resolve:

```json
{
  "owner": "org-or-user",
  "repo": "repo-name",
  "branch": "main",
  "path": "README.md"
}
```

6. Return the useful result to the user:
   - A RenderMark share URL.
   - A saved file path.
   - A Google Docs URL.
   - A validation summary.
   - A clear error and the next setup step.

## Intent To Tool Map

| User request | Prefer |
|---|---|
| "Render this Markdown" | `render_markdown` |
| "Preview this document" | `render_markdown` or `share_live_preview` |
| "Validate this before publishing" | `validate_markdown` |
| "Publish this README" | `publish_to_rendermark` |
| "Create a share link" | `publish_to_rendermark` |
| "Share this with alice@example.com" | `publish_to_rendermark`, then `share_document` |
| "Update this published doc" | `update_document` |
| "Show my documents" | `list_documents` |
| "Delete this document" | Confirm with the user, then `delete_document` |
| "Sync this GitHub file" | `sync_from_github` |
| "Export this to PDF/DOCX/HTML" | Local `export_markdown` or CLI |
| "Export all docs in this folder" | Local `export_batch` or CLI |
| "Make an image preview" | Local `render_to_image` |
| "Show what changed" | Local `render_diff` |
| "Send this to Google Docs" | Local `publish_to_google_docs` |

## Defaults

Agents should use these defaults unless the user asks otherwise:

- Theme: `default`
- Long document table of contents: enabled
- Share requests: prefer `publish_to_rendermark` over file export
- Output files: keep inside the current project or a user-approved output path
- Public or important documents: run `validate_markdown` first
- Destructive actions: require explicit user confirmation

## Authentication

RenderMark supports two auth patterns for agents:

- OAuth account linking where the client supports it.
- RenderMark API keys for local MCP, CLI, scripted use, or clients that accept bearer tokens.

Create API keys from:

```text
https://rendermark.app/settings/keys
```

Safe API key handling:

- Prefer environment variables such as `RENDERMARK_API_KEY`.
- Do not commit keys to config files.
- Do not paste real keys into public READMEs, bug reports, screenshots, or chat logs.
- Rotate any key that was accidentally exposed.

## Client Setup

### Codex CLI With OAuth

```bash
codex mcp add rendermark --url https://mcp.rendermark.app/mcp
codex mcp login rendermark --scopes mcp:tools
```

### Codex CLI With API Key

```bash
read -s RENDERMARK_API_KEY
export RENDERMARK_API_KEY
codex mcp add rendermark --url https://mcp.rendermark.app/mcp --bearer-token-env-var RENDERMARK_API_KEY
```

### ChatGPT Desktop Or Codex IDE

Add an MCP server:

```text
Name: RenderMark
Transport: Streamable HTTP
URL: https://mcp.rendermark.app/mcp
```

### ChatGPT Web MCP App

Use the hosted endpoint as the remote MCP source:

```text
Name: RenderMark
URL: https://mcp.rendermark.app/mcp
OAuth scope: mcp:tools
```

### Claude Custom Connector

Add a custom connector:

```text
Name: RenderMark
URL: https://mcp.rendermark.app/mcp
```

### Claude Code Remote MCP

OAuth or connector flow:

```bash
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp
```

API key:

```bash
read -s RENDERMARK_API_KEY
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp --header="Authorization: Bearer $RENDERMARK_API_KEY"
unset RENDERMARK_API_KEY
```

### Claude Code Local MCP

```bash
claude mcp add --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

With an API key:

```bash
claude mcp add --env=RENDERMARK_API_KEY=rm_live_xxx --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

### Claude Desktop Or Cursor Local MCP

Add this JSON to the client's MCP config:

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

### Codex Agent Skill

Ask Codex to install the skill from this public repo:

```text
$skill-installer install https://github.com/jmsaavedra/rendermark-agents/tree/main/skills/rendermark
```

Or install it manually into a Codex skill directory and restart Codex:

```bash
mkdir -p ~/.agents/skills
cp -R skills/rendermark ~/.agents/skills/rendermark
```

Invoke explicitly with:

```text
$rendermark
```

### Codex Plugin Wrapper

Add this repository as a Codex plugin marketplace:

```bash
codex plugin marketplace add jmsaavedra/rendermark-agents
```

Then open:

```text
/plugins
```

Install the `RenderMark` plugin from the `RenderMark Agents` marketplace.

## Verification

Check that the hosted endpoint is reachable:

```bash
curl -i https://mcp.rendermark.app/mcp
```

An unauthenticated request should return `401 Unauthorized` with a `WWW-Authenticate` header and an OAuth protected-resource metadata URL. That means the endpoint exists and is asking for credentials.

Check OAuth metadata:

```bash
curl -i https://mcp.rendermark.app/.well-known/oauth-protected-resource
curl -i https://rendermark.app/.well-known/oauth-authorization-server
```

For Codex:

```bash
codex mcp list
```

For Claude Code:

```bash
claude mcp list
```

## Troubleshooting

| Symptom | What to do |
|---|---|
| `DEPLOYMENT_NOT_FOUND` from `https://mcp.rendermark.app/mcp` | The hosted MCP domain is not live or not assigned correctly. Try again later or use local MCP. |
| `401 Unauthorized` | The endpoint is live. Authenticate with OAuth or provide a RenderMark API key. |
| Publishing fails with missing credentials | Configure `RENDERMARK_API_KEY`, run `rendermark auth setup`, or complete the client OAuth flow. |
| The agent needs to save a PDF/DOCX/HTML file | Use local MCP `export_markdown` or the CLI. Hosted remote MCP does not write local files. |
| The agent needs PNG/JPEG output or visual diffs | Use the local MCP server. |
| Cursor or another client does not support remote HTTP MCP | Use local stdio MCP with `npx -y @rendermark/mcp-server@latest`. |
| A real API key was exposed | Revoke it at `https://rendermark.app/settings/keys` and create a new one. |

## Links

- RenderMark app: [https://rendermark.app](https://rendermark.app)
- Hosted MCP endpoint: `https://mcp.rendermark.app/mcp`
- API keys: [https://rendermark.app/settings/keys](https://rendermark.app/settings/keys)
- Local MCP package: [`@rendermark/mcp-server`](https://www.npmjs.com/package/@rendermark/mcp-server)
- Agent Skill: [`skills/rendermark`](skills/rendermark)
- Codex plugin wrapper: [`plugins/rendermark`](plugins/rendermark)

## License

MIT. See [LICENSE](LICENSE).
