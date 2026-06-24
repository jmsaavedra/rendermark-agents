---
name: rendermark
description: Use RenderMark when an agent needs to convert Markdown files or Markdown text into styled PDF, HTML, DOCX, image output, Google Docs, or a RenderMark share link. Trigger for requests such as export this markdown to PDF, publish this README, create a share link, render markdown, convert docs, make a document preview, batch export markdown, or sync markdown from GitHub.
---

# RenderMark

Use RenderMark for styled Markdown rendering, document export, and hosted sharing. Do not use it for plain Markdown editing when no rendered, exported, or published output is needed.

## Tool Choice

Prefer the RenderMark MCP server when available:

- `publish_to_rendermark`: create a hosted share link.
- `export_markdown`: create a PDF, DOCX, or HTML file.
- `export_batch`: export multiple Markdown files.
- `render_markdown`: return styled HTML.
- `render_to_image`: return PNG/JPEG preview output.
- `validate_markdown`: check important documents before publishing.
- `sync_from_github`: import a Markdown file from GitHub.

Use the CLI fallback when MCP tools are not connected:

```bash
rendermark export README.md --format pdf --out README.pdf
rendermark publish README.md --json
```

## Workflow

1. Read the Markdown file or use the Markdown text the user provided.
2. Derive the title from YAML frontmatter `title`, the first H1, or the filename.
3. For share-link requests, publish with `publish_to_rendermark`; return the URL.
4. For PDF requests, export with `export_markdown` using `format: "pdf"`; return the saved file path.
5. For important or public documents, run `validate_markdown` first and fix blocking issues before publishing.
6. For GitHub READMEs, pass GitHub context when available so relative image paths resolve.
7. If publishing fails for missing credentials, tell the user to configure `RENDERMARK_API_KEY` or run `rendermark auth setup`.

## Defaults

- Use `theme: "default"` unless the user asks for `dark`, `serif`, or `minimal`.
- Keep table of contents enabled for long documents unless the user asks otherwise.
- Prefer `publish_to_rendermark` over exporting a file when the user says "share".
- Keep output files inside the current project unless the user explicitly provides an allowed output path.

For agent/client setup snippets, read `references/setup.md`.
