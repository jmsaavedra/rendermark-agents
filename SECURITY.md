# Security Policy

## Supported Scope

Security reports for this repository should relate to public agent integrations:

- Prompt-injection risk in skill instructions
- Unsafe MCP or CLI setup guidance
- Secret-handling mistakes in examples
- Plugin or marketplace metadata issues

Security issues in the private RenderMark application, API, billing, database, or deployment infrastructure are handled through RenderMark's private security process.

## Reporting A Vulnerability

Do not open a public issue for a vulnerability.

Email: security@rendermark.app

Include:

- A short description of the issue
- Reproduction steps
- Affected file or integration
- Potential impact
- Suggested fix, if known

We aim to acknowledge reports within 5 business days.

## Secrets

Never commit:

- API keys
- OAuth client secrets
- RenderMark API tokens
- Customer data
- Private deployment configuration

Use placeholders such as `rm_live_xxx` in examples.
