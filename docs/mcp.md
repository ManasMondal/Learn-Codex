# MCP (Model Context Protocol) setup

MCP is the optional integration layer for Codex to access external context or
tools. It is separate from the Python application's future agent tools: Codex
MCP configuration gives the coding assistant tools; it does not automatically
add those tools to agents built with Microsoft Agent Framework.

This repository configures GitHub MCP at project scope in `.codex/config.toml`.
Add other servers only when a concrete
workflow needs them, after checking the server's owner, authentication, scopes,
network behavior, and tool side effects. Prefer read-only tools and explicit
approval for writes. Never commit credentials or tokens.

## Configure Codex MCP

Codex reads user-level MCP settings from `~/.codex/config.toml`. This GitHub
server is intentionally project-scoped in `.codex/config.toml`, so it travels
with this repository. Codex loads project config only for trusted projects;
review and trust the workspace when prompted. `codex mcp add` writes to the
user-level config, so do not use it to add this repository-scoped server.
Never put credentials in project configuration.

List and inspect configured servers:

```powershell
codex mcp list
codex mcp --help
```

Example shape for a vetted local stdio server (replace every placeholder; this
is documentation only and is not active configuration):

```toml
[mcp_servers.example]
command = "replace-with-local-server-command"
args = ["replace-with-server-arguments"]
enabled = true
default_tools_approval_mode = "prompt"
startup_timeout_sec = 10
tool_timeout_sec = 60
```

For a vetted Streamable HTTP server, use `url` instead of `command`/`args` and
use the documented OAuth flow or an environment-variable credential reference.
Do not hard-code bearer tokens in TOML.

## MCP decision checklist

- What exact external data or action is missing from the local workspace?
- Is there an official/maintained server and an approved authentication path?
- Can the server be read-only or restricted to an allow-list of tools?
- Are write/destructive tools gated by approval?
- Does its data handling comply with the project's privacy requirements?
- How can a developer disable and verify the connection?

Codex-side MCP setup does not configure the runtime tools for the future Python
agents. Add agent tools through Microsoft Agent Framework intentionally, with
separate application-level authentication and authorization.

## GitHub MCP (project-level configuration)

`.codex/config.toml` configures the official GitHub remote MCP server for this
repository. The file contains only the endpoint, environment-variable name,
and non-secret restrictions:

- Read-only mode is enabled at the server.
- Toolsets are limited to repositories, issues, and pull requests.
- The credential value is not stored in this repository.

Each developer must create a fine-grained GitHub token limited to the
repositories and read permissions they need, set it locally as the environment
variable `GITHUB_PAT_TOKEN`, and restart Codex. Do not commit or paste the token
into chat, source files, `.env`, or this config. Codex may ask you to trust the
project configuration before loading it.

Inspect the project config with `Get-Content .codex/config.toml`. The command
`codex mcp list` reports user-level servers; GitHub should no longer appear
there. After
setting the environment variable, reopen this trusted workspace and verify
the GitHub tools are available. Then test with a harmless read-only lookup in
a repository your token can access. A config entry alone does not prove that
authentication works.

