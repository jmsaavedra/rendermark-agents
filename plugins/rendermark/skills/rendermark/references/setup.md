# RenderMark Setup Reference

Use this reference only when the user asks to configure or troubleshoot RenderMark, or when the requested RenderMark tools are unavailable. Installing the `rendermark` skill does not install MCP or CLI tools. If the user's request is only to install the skill, do not perform the steps below.

## Setup Workflow

1. Inspect the client's available tools and existing MCP configuration. Do not add a duplicate `rendermark` entry when one already works.
2. Choose hosted MCP for hosted links, previews, validation, sync, and document management. Choose local MCP for PDF, DOCX, HTML files, images, batch export, visual diffs, or Google Docs. Use the CLI only when MCP is unavailable and the user needs PDF/DOCX/HTML export or hosted publishing.
3. Prefer OAuth for hosted MCP. Use a RenderMark API key only for local MCP, CLI, scripts, or clients that cannot complete OAuth.
4. Make configuration changes only on a surface where the user has authorized them. For inaccessible account or organization settings, give the exact remaining UI step and do not claim setup is complete.
5. Verify the connection and tool discovery before reporting success.

## Hosted MCP

```text
Name: RenderMark
URL: https://mcp.rendermark.app/mcp
OAuth scope: mcp:tools
```

### Codex And ChatGPT Desktop Plugin

The plugin includes both this skill and the hosted MCP connection:

```bash
codex plugin marketplace add jmsaavedra/rendermark-agents
```

Open `/plugins`, select **RenderMark Agents**, install **RenderMark**, complete OAuth, and start a new task. Plugins are not available in the Codex IDE extension or mobile.

### Codex Direct MCP

Use direct MCP when the plugin is unavailable or the user wants only the connection:

```bash
codex mcp add rendermark --url https://mcp.rendermark.app/mcp
codex mcp login rendermark --scopes mcp:tools
codex mcp list
```

With an API key instead of OAuth:

```bash
read -s RENDERMARK_API_KEY
export RENDERMARK_API_KEY
codex mcp add rendermark --url https://mcp.rendermark.app/mcp --bearer-token-env-var RENDERMARK_API_KEY
```

### ChatGPT Web

ChatGPT web does not use local Codex MCP configuration. In Work mode, install the RenderMark plugin when available. For development or testing, enable Developer mode, create a plugin app, use the hosted MCP URL, and complete OAuth with scope `mcp:tools`.

### Claude And Claude Desktop

Open **Settings > Connectors > Add custom connector**, enter the hosted MCP name and URL above, select **Connect**, and complete OAuth. Team and Enterprise organizations may require an owner to enable the connector. Add remote connectors through Settings; Claude Desktop does not load remote URLs from `claude_desktop_config.json`.

### Claude Code

```bash
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp
```

Run `/mcp` to authenticate and verify the connection.

With an API key instead of OAuth:

```bash
read -s RENDERMARK_API_KEY
claude mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp --header="Authorization: Bearer $RENDERMARK_API_KEY"
unset RENDERMARK_API_KEY
```

Claude expands and stores the authorization header in its private user configuration. Do not print, share, or commit that file.

### Gemini CLI

```bash
gemini mcp add --transport http --scope user rendermark https://mcp.rendermark.app/mcp
gemini mcp list
```

Run `/mcp auth rendermark` in Gemini CLI to complete OAuth, then run `/mcp list` to confirm the server is connected and its tools are present.

### Other Remote MCP Clients

For Antigravity, GitHub Copilot, Cursor, Windsurf / Devin Desktop, and other clients with Streamable HTTP and OAuth support, use the hosted MCP name, URL, and scope above in the client's MCP settings. Use the client's native UI or documented configuration format rather than guessing a file path or field name.

## Local MCP

Local MCP requires Node.js and npm. PDF and image rendering also require a compatible Chrome installation or a configured `BROWSERLESS_API_KEY`.

### Claude Code

```bash
claude mcp add --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

With an API key stored in Claude's private user configuration:

```bash
claude mcp add --env=RENDERMARK_API_KEY=rm_live_xxx --transport stdio --scope user rendermark -- npx -y @rendermark/mcp-server@latest
```

### Gemini CLI

```bash
gemini mcp add --scope user rendermark npx -y @rendermark/mcp-server@latest
gemini mcp list
```

### Cursor Or Clients Using `mcpServers` JSON

Add this to the client's private user configuration or project MCP file:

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

After the server starts, run `setup_api_key`, or add `RENDERMARK_API_KEY` through the client's private environment configuration. Do not place a real key in a committed project file.

For a client with a native MCP form, enter:

```text
Name: RenderMark
Command: npx
Arguments: -y @rendermark/mcp-server@latest
```

## CLI Fallback

```bash
npm install -g @rendermark/mcp-server
rendermark auth setup
rendermark export README.md --format pdf --out README.pdf
rendermark publish README.md --json
```

Publishing requires `RENDERMARK_API_KEY` or credentials stored in `~/.rendermark/config.json`.

## Verify

Use the client's server list or MCP status UI. Common commands are:

```bash
codex mcp list
claude mcp list
gemini mcp list
```

Then run one harmless request:

```text
Validate this Markdown without publishing it: # RenderMark test
```

Do not report success until the RenderMark server is connected and `validate_markdown` or equivalent RenderMark tools are visible. A `401 Unauthorized` response from the hosted URL means the server is live but authentication is incomplete.

## Credential Safety

- Prefer OAuth for hosted clients.
- Use placeholders such as `rm_live_xxx` in examples.
- Keep keys in environment variables or private credential stores.
- Never print or commit real API keys.
- Revoke any exposed key at `https://rendermark.app/settings/keys`.
