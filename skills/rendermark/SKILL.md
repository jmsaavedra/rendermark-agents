---
name: rendermark
description: Render, validate, export, publish, sync, manage, or share Markdown with RenderMark. Use for requests to create a hosted document or preview, export Markdown to PDF/DOCX/HTML/image/Google Docs, compare versions, sync a GitHub Markdown file, or read, list, update, share, or delete RenderMark documents. Do not use for plain Markdown editing with no rendered, published, synced, or exported output.
---

# RenderMark

Use RenderMark for styled Markdown output and hosted document workflows. Inspect the available RenderMark tools before choosing a workflow because hosted clients expose a remote-safe subset and local clients expose the full tool set.

## Tool Choice

Use hosted MCP tools for URL-based or remote-safe results:

- `publish_to_rendermark`: create a hosted share link.
- `render_markdown`: return styled HTML.
- `validate_markdown`: check important documents before publishing.
- `share_live_preview`: create a temporary preview URL.
- `read_document`, `list_documents`, `update_document`: manage existing documents.
- `share_document`: share a published document with email recipients.
- `delete_document`: delete only after explicit user confirmation.
- `sync_from_github`: import a Markdown file from GitHub.

Use local MCP tools when the user needs a file or local-only integration:

- `export_markdown`: create a PDF, DOCX, or HTML file.
- `export_batch`: export multiple Markdown files.
- `render_to_image`: create PNG/JPEG output.
- `render_diff`: compare two Markdown versions visually.
- `publish_to_google_docs`: create a Google Doc.

If a needed local tool is unavailable, explain that the user must install local MCP. Use the CLI only for PDF/DOCX/HTML export or hosted publishing when MCP is unavailable:

```bash
rendermark export README.md --format pdf --out README.pdf
rendermark publish README.md --json
```

## Workflow

1. Read the Markdown file or use the Markdown text the user provided.
2. Derive the title from YAML frontmatter `title`, the first H1, or the filename.
3. Choose the tool from the requested outcome, not from an assumed transport.
4. For important or public documents, run `validate_markdown` first and fix blocking issues before publishing.
5. For GitHub Markdown, pass owner, repo, branch, and path when available so relative assets resolve.
6. Ask for explicit confirmation immediately before `delete_document`.
7. Return the resulting URL, saved file path, Google Docs URL, or validation summary.
8. If authentication fails, direct the user to OAuth, `RENDERMARK_API_KEY`, or `rendermark auth setup` without printing credentials.

## Defaults

- Use `theme: "default"` unless the user asks for `dark`, `serif`, or `minimal`.
- Keep table of contents enabled for long documents unless the user asks otherwise.
- Prefer `publish_to_rendermark` over exporting a file when the user says "share".
- Keep output files inside the current project unless the user explicitly provides an allowed output path.
- Never place API keys in source files, issue comments, screenshots, or public output.

For agent/client setup snippets, read `references/setup.md`.
