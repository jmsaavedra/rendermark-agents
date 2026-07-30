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

> [!IMPORTANT]
> **Do not clone this repository to install RenderMark, and do not place a copy of it in the user's project.** This repository is the distribution source, not an installable project dependency. First determine the current agent surface, find it in the installation index below, and follow the linked instructions for that surface. If an installation flow explicitly requires downloading files, use the direct skill URL or a temporary directory as documented; a temporary checkout is not the installation.

## Find Your Surface

| Current surface | Follow these instructions |
|---|---|
| Codex app, Codex CLI, or ChatGPT desktop Work mode | [Codex And ChatGPT Desktop](#codex-and-chatgpt-desktop) |
| Codex IDE extension | [Codex And ChatGPT Desktop](#codex-and-chatgpt-desktop) and use the direct hosted MCP instructions |
| ChatGPT web Work mode | [ChatGPT Web](#chatgpt-web) |
| Claude or Claude Desktop | [Claude And Claude Desktop](#claude-and-claude-desktop) |
| Claude Code | [Claude Code](#claude-code) |
| Cursor | [Cursor](#cursor) |
| Gemini CLI, Antigravity, GitHub Copilot, Windsurf, Devin Desktop, or another MCP client | [Other MCP Clients](#other-mcp-clients) |
| A shell-only agent without MCP support | [CLI Only](#cli-only) |
| A request for only the standalone skill, without RenderMark tools | [Install The Standalone Skill](#install-the-standalone-skill) |

Do not run `git clone` as an installation step. After selecting the surface, use [Choose What To Install](#choose-what-to-install) to distinguish a full RenderMark setup from a standalone-skill-only request.

## Choose What To Install

Use this prompt when you want a usable RenderMark integration, not just the standalone skill instructions:

```text
Please read the README, then fully install RenderMark for this agent using the documented setup for this surface. Do not clone the repository into my current project:
https://github.com/jmsaavedra/rendermark-agents
```

Use this narrower prompt only when you want the standalone skill without RenderMark tools:

```text
Please install only the standalone RenderMark skill from:
https://github.com/jmsaavedra/rendermark-agents
```

Agents must route the request by the user's intent:

| User intent | Install | Result |
|---|---|---|
| "Install this skill" or "install the standalone skill" | Standalone skill only | RenderMark workflow instructions, with no MCP connection or CLI |
| "Install RenderMark for Codex/ChatGPT Desktop," "fully install RenderMark," or easiest hosted RenderMark use on a supported OpenAI desktop surface | OpenAI plugin wrapper | Standalone skill plus the hosted RenderMark MCP connection |
| "Connect RenderMark," "MCP only," plugin unavailable, or Codex IDE extension target | Direct hosted MCP | Hosted RenderMark tools without the plugin wrapper |
| Local PDF, DOCX, HTML, image, batch export, visual diff, or Google Docs workflow | Local MCP; use the CLI only when MCP is unavailable | Local files or a Google Docs URL |

On other agent providers, "fully install RenderMark" means installing the standalone skill when that surface supports skills, connecting the recommended hosted MCP integration, completing authentication, and verifying that RenderMark tools are discoverable. Do not add the local MCP server or CLI unless the requested workflow needs local output.

### What Counts As Installed

- **Standalone skill installed:** `rendermark` appears in the surface's discovered skills after any required restart or new task.
- **Direct hosted MCP installed:** the `rendermark` server is enabled and authenticated, and RenderMark tools are discoverable.
- **Local MCP installed:** the local server starts successfully and RenderMark tools are discoverable.
- **Fully installed in Codex or ChatGPT Desktop:** the RenderMark plugin wrapper is installed, RenderMark OAuth is complete, a new task has been started, and RenderMark tools are discoverable.

Downloading the repository, generating an upload bundle, adding a marketplace source, writing an MCP configuration entry, or giving the user instructions is not by itself a completed installation. An agent must verify the applicable state above or clearly state which user action remains.

## Install The Standalone Skill

### Instructions For AI Agents

If you are the agent handling that request:

1. First apply the intent routing in [Choose What To Install](#choose-what-to-install). Continue here only for a standalone-skill request or as the skill portion of a full setup on a non-OpenAI provider.
2. Treat `https://github.com/jmsaavedra/rendermark-agents/tree/main/skills/rendermark` as the skill source. The repository root also contains plugin and marketplace files and is not itself a skill. Do not clone or leave the repository in the user's current project; use a temporary checkout if files must be downloaded.
3. Inspect `skills/rendermark/SKILL.md` and its referenced files before installation.
4. On a local coding-agent surface with shell access and Node.js, select your agent ID from the table below and run the global installation command. Antigravity is the exception described below. Use project scope only when the user explicitly asks to install the skill in the current repository or when you are a cloud coding agent whose persistent scope is that repository.
5. Verify that `rendermark` appears in the agent's discovered skills. Restart or open a new task if the surface does not hot-reload skills.
6. Do not report a successful installation if you only read the repository, generated an upload bundle, or gave the user instructions. State exactly which user action remains.
7. A standalone-skill request adds workflow instructions only. Do not configure MCP, request credentials, or install the RenderMark CLI for that request. For a full setup request, continue to [Connect RenderMark](#connect-rendermark).

### Local Coding Agents

Use this non-interactive command, replacing `<agent-id>` with the current agent's ID:

```bash
npx -y skills add https://github.com/jmsaavedra/rendermark-agents/tree/main/skills/rendermark --skill rendermark --global --agent <agent-id> --yes
```

| Provider | Surface | Type | Agent ID | Verify / official docs |
|---|---|---|---|---|
| OpenAI | Codex app, Codex CLI, Codex IDE extension | Desktop, CLI, IDE | `codex` | Open a new task if needed. [Codex skills docs](https://learn.chatgpt.com/docs/build-skills) |
| OpenAI | Codex cloud | Cloud coding agent | `codex` | Use project scope. [Codex skills docs](https://learn.chatgpt.com/docs/build-skills) |
| Anthropic | Claude Code, Claude Code Desktop | CLI, desktop | `claude-code` | Invoke `/rendermark` or allow automatic loading. [Claude Code skills docs](https://code.claude.com/docs/en/slash-commands) |
| Google | Gemini CLI | CLI | `gemini-cli` | Run `gemini skills list`. [Gemini CLI skills docs](https://geminicli.com/docs/cli/using-agent-skills/) |
| Google | Antigravity | Desktop IDE | `antigravity` | Use project scope or the manual global directory below. [Antigravity skills docs](https://antigravity.google/docs/skills) |
| GitHub | GitHub Copilot CLI, Copilot app, VS Code agent mode | CLI, desktop, IDE | `github-copilot` | Invoke `/rendermark` or allow automatic loading. [GitHub Copilot skills docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) |
| Cursor | Cursor IDE, Cursor CLI | Desktop IDE, CLI | `cursor` | Open **Customize > Skills** or invoke `/rendermark`. [Cursor skills docs](https://cursor.com/docs/skills) |
| Cognition | Windsurf / Devin Desktop | Desktop IDE | `windsurf` | Invoke `@rendermark` or allow automatic loading. [Windsurf skills docs](https://docs.devin.ai/desktop/cascade/skills) |

The `skills` CLI supports many additional coding agents. Use the current ID from its [supported-agent list](https://github.com/vercel-labs/skills#supported-agents) rather than guessing an installation directory.

For a project-scoped or cloud-agent installation, run this from the root of the repository that should own the skill and omit `--global`:

```bash
npx -y skills add https://github.com/jmsaavedra/rendermark-agents/tree/main/skills/rendermark --skill rendermark --agent <agent-id> --yes
```

This is the appropriate persistent installation for GitHub Copilot coding agent, Cursor cloud agents, and other repository-backed agents. Commit the generated skill files only when the user's request authorizes a repository change.

Use that project-scoped command for Antigravity because it installs to the documented `.agents/skills/rendermark` workspace path. For an Antigravity global installation, copy the skill folder to `~/.gemini/config/skills/rendermark` instead.

Verify a global installation with:

```bash
npx -y skills list --global --agent <agent-id>
```

### Hosted Chat Apps

Hosted chat apps generally cannot write to local agent directories. Use the surface's native skill creator or upload flow. If the surface cannot fetch and install the GitHub folder directly, create an upload bundle that preserves `SKILL.md`, `agents/`, and `references/`:

```bash
output_path="$PWD/rendermark-skill.zip"
work_dir="$(mktemp -d)"
git clone --depth 1 https://github.com/jmsaavedra/rendermark-agents.git "$work_dir/rendermark-agents"
(cd "$work_dir/rendermark-agents/skills" && zip -r "$output_path" rendermark)
```

The agent should attach `rendermark-skill.zip` when its surface supports generated file downloads, then use the steps below.

| Provider | Surface | Type | Exact installation path |
|---|---|---|---|
| OpenAI | ChatGPT web, desktop, or mobile | Web, desktop, mobile | On an eligible account, ask ChatGPT to create a skill from the direct skill URL above. If it cannot complete the account-level install, open **Plugins > Skills > Create > Upload from your computer** on web or desktop and upload the skill bundle. Install the desktop copy and the web/mobile copy separately because Personal Skills do not sync between them. [ChatGPT skills docs](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Anthropic | Claude web, Claude Desktop Chat, Claude Mobile, Claude Cowork | Web, desktop, mobile | Enable code execution, then open **Customize > Skills > + > Create skill > Upload a skill** on web or desktop and upload the skill bundle. [Claude skills docs](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Google | Gemini Spark in Gemini web, Mac app, or mobile | Web, desktop, mobile | In Gemini web or the Mac app, open **Spark > Skills > Upload**, upload `SKILL.md` or the skill bundle, and select **Create**. The installed skill is then available in Spark on mobile, but full skill management remains web-only. Availability depends on account, subscription, and region. [Gemini Apps skills docs](https://support.google.com/gemini/answer/17094296) |
| Google | Standard Gemini chat or Gemini in Chrome | Web, mobile, browser | These surfaces do not import this packaged Agent Skill from GitHub. Switch to Gemini Spark or Gemini CLI; do not recreate a prompt shortcut and report it as the installed skill. [Gemini in Chrome docs](https://support.google.com/gemini/answer/16988996) |

If the current chat surface has no skill installer, upload control, code execution, or permission to change account settings, it cannot complete the installation. It should provide the bundle when possible, identify the closest supported surface above, and clearly say that the skill is not installed yet.

### Manual Installation

When Node.js is unavailable but the agent can download files, copy the complete `skills/rendermark` folder to the current surface's user-level directory:

| Agent | User-level skill directory |
|---|---|
| Codex | `~/.agents/skills/rendermark` |
| Claude Code | `~/.claude/skills/rendermark` |
| Gemini CLI | `~/.gemini/skills/rendermark` |
| Antigravity | `~/.gemini/config/skills/rendermark` |
| GitHub Copilot | `~/.agents/skills/rendermark` or `~/.copilot/skills/rendermark` |
| Cursor | `~/.agents/skills/rendermark` or `~/.cursor/skills/rendermark` |
| Windsurf / Devin Desktop | `~/.codeium/windsurf/skills/rendermark` |

For repository scope, prefer the cross-agent `.agents/skills/rendermark` directory when the target agent supports it. Claude Code also supports `.claude/skills/rendermark`, and Windsurf supports `.windsurf/skills/rendermark`.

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

## Connect RenderMark

The standalone skill contains instructions but no network connection or executable RenderMark tools. Configure one of these integrations only when the user wants the skill to render, publish, export, sync, or manage documents:

| Vendor | Agent type | Client | Recommended setup | Instructions |
|---|---|---|---|---|
| OpenAI | Desktop app or CLI | Codex app, ChatGPT desktop Work mode, Codex CLI | RenderMark plugin, or hosted MCP directly | [Codex And ChatGPT Desktop](#codex-and-chatgpt-desktop) |
| OpenAI | IDE extension | Codex IDE extension | Hosted MCP directly; plugins are not available in the IDE extension | [Codex And ChatGPT Desktop](#codex-and-chatgpt-desktop) |
| OpenAI | Web | ChatGPT web Work mode | RenderMark plugin when available, or developer-mode hosted MCP for testing | [ChatGPT Web](#chatgpt-web) |
| Anthropic | Web or desktop app | Claude, Claude Desktop | Remote custom connector to hosted MCP | [Claude And Claude Desktop](#claude-and-claude-desktop) |
| Anthropic | CLI or terminal agent | Claude Code | Hosted MCP with OAuth, hosted MCP with API key, or local MCP | [Claude Code](#claude-code) |
| Cursor | Desktop IDE | Cursor | Local MCP for the broadest capability set | [Cursor](#cursor) |
| Google | CLI or desktop IDE | Gemini CLI, Antigravity | Hosted MCP when supported, or local MCP | [Other MCP Clients](#other-mcp-clients) |
| GitHub | CLI, desktop, IDE, or cloud agent | GitHub Copilot | Hosted MCP when supported, or local MCP for local surfaces | [Other MCP Clients](#other-mcp-clients) |
| Cognition | Desktop IDE | Windsurf / Devin Desktop | Hosted MCP when supported, or local MCP | [Other MCP Clients](#other-mcp-clients) |
| Standards-based MCP clients | Web, desktop, IDE, or CLI | Any client with Streamable HTTP/OAuth or stdio MCP support | Hosted MCP when possible; local MCP for filesystem exports | [Other MCP Clients](#other-mcp-clients) |
| Shell-only agents | CLI or terminal agent | Agents that can run shell commands but cannot use MCP | RenderMark CLI fallback | [CLI Only](#cli-only) |

### Codex And ChatGPT Desktop

The RenderMark plugin is the recommended OpenAI installation. It bundles the agent workflow and hosted MCP connection.

Before plugin or direct MCP setup, inspect the existing configuration:

```bash
codex mcp list
```

If `rendermark` already exists, is enabled, has completed OAuth, and exposes RenderMark tools, do not add another direct MCP entry. If the user specifically requested the plugin wrapper or a full Codex/ChatGPT Desktop installation, explain that the plugin also supplies the hosted MCP connection and may duplicate the existing direct entry unless the client deduplicates it. Ask whether to keep the direct entry or switch to plugin-managed setup; do not remove or replace a working entry without confirmation.

To add the RenderMark marketplace source:

```bash
codex plugin marketplace add jmsaavedra/rendermark-agents
```

This command adds the marketplace source. It does **not** install the RenderMark plugin.

To finish the plugin installation:

1. Open `/plugins` in Codex or the ChatGPT desktop app.
2. Select the **RenderMark Agents** marketplace.
3. Install **RenderMark** and complete the RenderMark sign-in prompt.
4. Start a new task so the installed skill and tools are available.
5. Confirm that RenderMark tools are discoverable in the new task.

Do not report RenderMark as fully installed before all five steps are complete. If the agent cannot operate `/plugins`, OAuth, or the new task, it must identify those as remaining user actions. For Codex and ChatGPT Desktop, "fully installed" means the plugin wrapper is installed, OAuth is complete, a new task has been started, and RenderMark tools are discoverable.

To connect only the hosted MCP server without the plugin:

```bash
codex mcp list
codex mcp add rendermark --url https://mcp.rendermark.app/mcp
codex mcp login rendermark --scopes mcp:tools
codex mcp list
```

Run `codex mcp add` only when the preflight list confirms that no working `rendermark` entry exists. After login, start a new task if required and confirm that RenderMark tools are discoverable before reporting success.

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
| The agent cannot find a skill at the repository root | Use the direct skill URL: `https://github.com/jmsaavedra/rendermark-agents/tree/main/skills/rendermark`. |
| The agent says installation succeeded after only reading the URL or creating a ZIP | The skill is not installed. Verify it in the surface's skill list or complete the documented upload flow. |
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
- [OpenAI Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [OpenAI Codex skills documentation](https://learn.chatgpt.com/docs/build-skills)
- [Anthropic custom connector documentation](https://support.anthropic.com/en/articles/11175166-about-custom-integrations-using-remote-mcp)
- [Anthropic Claude skills documentation](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Anthropic Claude Code skills documentation](https://code.claude.com/docs/en/slash-commands)
- [Claude Code MCP documentation](https://docs.anthropic.com/en/docs/claude-code/mcp)
- [Cursor MCP documentation](https://docs.cursor.com/context/model-context-protocol)
- [Cursor Agent Skills documentation](https://cursor.com/docs/skills)
- [Gemini Apps skills documentation](https://support.google.com/gemini/answer/17094296)
- [Gemini CLI skills documentation](https://geminicli.com/docs/cli/using-agent-skills/)
- [Google Antigravity skills documentation](https://antigravity.google/docs/skills)
- [GitHub Copilot Agent Skills documentation](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
- [Windsurf / Devin Desktop Skills documentation](https://docs.devin.ai/desktop/cascade/skills)
- [`skills` CLI and supported agents](https://github.com/vercel-labs/skills#supported-agents)
- [MCP specification](https://modelcontextprotocol.io/specification/latest)
- [Agent Skills specification](https://agentskills.io/specification)
- [Support](SUPPORT.md)
- [Security policy](SECURITY.md)
- [Contributing](CONTRIBUTING.md)

## License

MIT. See [LICENSE](LICENSE).
