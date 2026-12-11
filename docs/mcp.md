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

`.codex/config.toml` enables the GitHub `repos` toolset for this repository:
read tools are available, and write tools are exposed with Codex's approval
mode set to `writes`, so write calls require approval. The server is not in
read-only mode. The configuration is project-scoped; Codex loads it only when
the workspace is trusted.

The PAT value is not stored in the repository. To create `Learning-Codex` and
push this local commit, `GITHUB_PAT_TOKEN` must be a fine-grained token with:

- Repository creation: **write**
- Contents: **write**
- Access to the target repository/account as required by GitHub

GitHub's fine-grained token permissions distinguish repository creation from
repository contents writes. If the repo does not exist yet, use a short expiry
and the narrowest repository access GitHub permits for the creation step; then
reduce or revoke the token after publishing. Never paste the token into chat or
commit it to `.env` or project config.

After updating the PAT in the local `GITHUB_PAT_TOKEN` environment variable,
fully restart Codex and reopen this trusted workspace. Use GitHub MCP for the
read/write operation; inspect the tool request and approve only the intended
repository creation/push actions.
