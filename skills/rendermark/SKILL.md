---
name: rendermark
description: Set up and use RenderMark to render, validate, export, publish, preview, sync, manage, or share Markdown. Use for configuring or troubleshooting RenderMark MCP or CLI connections; creating hosted documents or previews; exporting Markdown to PDF, DOCX, HTML, image, or Google Docs; comparing versions; syncing GitHub Markdown; or reading, listing, updating, sharing, or deleting RenderMark documents. Do not use for plain Markdown editing when no RenderMark output or document operation is requested.
---

# RenderMark

Use RenderMark for styled Markdown output and hosted document workflows. Inspect the available RenderMark tools before choosing a workflow because hosted clients expose a remote-safe subset and local clients expose the full tool set.

If the user asks to configure or troubleshoot RenderMark, or if the required tools are unavailable, read `references/setup.md`. Installing this skill alone does not connect RenderMark tools. Do not add a second MCP entry when a working RenderMark connection already exists.

## Tool Choice

Use hosted MCP tools for URL-based or remote-safe results:

- `publish_to_rendermark`: publish source Markdown and create a persistent hosted link.
- `render_markdown`: return styled HTML.
- `validate_markdown`: check important documents before publishing.
- `share_live_preview`: create a temporary preview URL.
- `read_document`, `list_documents`, `update_document`: manage existing documents.
- `share_document`: grant email recipients access to an existing published document.
- `delete_document`: delete only after explicit user confirmation.
- `sync_from_github`: import a Markdown file from GitHub.

Use local MCP tools when the user needs a file or local-only integration:

- `export_markdown`: create a PDF, DOCX, or HTML file.
- `export_batch`: export multiple Markdown files.
- `render_to_image`: create PNG/JPEG output.
- `render_diff`: compare two Markdown versions visually.
- `publish_to_google_docs`: create a Google Doc.
- `setup_api_key`: save a RenderMark API key in the local credential store.
- `get_rendermark_instructions`: retrieve current server-provided workflow guidance when needed.

If a needed local tool is unavailable, read `references/setup.md` and explain or perform the appropriate setup within the user's authorization. Use the CLI only for PDF/DOCX/HTML export or hosted publishing when MCP is unavailable and the `rendermark` command is installed:

```bash
rendermark export README.md --format pdf --out README.pdf
rendermark publish README.md --json
```

## Workflow

1. Inspect available RenderMark tools. For setup or connection failures, read `references/setup.md` before changing configuration.
2. Read the Markdown file or use the Markdown text the user provided.
3. Derive the title from YAML frontmatter `title`, the first H1, or the filename.
4. Choose the tool from the requested outcome, not from an assumed transport.
5. For important or public documents, run `validate_markdown` before publishing. Fix source content only when the user requested or approved edits; otherwise report blocking issues before continuing.
6. For GitHub Markdown, pass owner, repo, branch, and path when available so relative assets resolve.
7. When an existing document target is ambiguous, list or read documents and ask the user to choose before updating, sharing, or deleting.
8. Ask for explicit confirmation immediately before `delete_document`.
9. Return the resulting URL, saved file path, Google Docs URL, validation summary, or actionable setup error.
10. If authentication fails, follow `references/setup.md` without printing credentials or claiming the connection succeeded.

## Defaults

- Use `theme: "default"` unless the user asks for `dark`, `serif`, or `minimal`.
- Keep table of contents enabled for long documents unless the user asks otherwise.
- When the user says "share" for source Markdown, use `publish_to_rendermark`; when they name an existing document and recipients, use `share_document`.
- Keep output files inside the current project unless the user explicitly provides an allowed output path.
- Never place API keys in source files, issue comments, screenshots, or public output.
