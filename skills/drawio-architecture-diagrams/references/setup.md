# Setup: installing the pieces

Read this only when the initial check in `SKILL.md` found something missing and the person agreed to install it. Do not install anything or change configuration without their approval.

## draw.io desktop

- Windows: `winget install JGraph.Draw`
- macOS: `brew install --cask drawio`
- Linux: `.deb` or `.rpm` package from github.com/jgraph/drawio-desktop/releases. On a machine without a display, export with `xvfb-run -a drawio --no-sandbox ...`.
- No package manager: installer at drawio.com.

## Node.js

Installer at nodejs.org, or `winget install OpenJS.NodeJS.LTS` on Windows and `brew install node` on macOS.

## draw.io MCP

In every tool the server is called `drawio`, the command is `npx` and the arguments are `-y @drawio/mcp`. Register it in the tool you are using:

- **Claude Code:** `claude mcp add drawio -- npx -y @drawio/mcp`
- **Codex:** `codex mcp add drawio -- npx -y @drawio/mcp`, or in `~/.codex/config.toml`:
  ```toml
  [mcp_servers.drawio]
  command = "npx"
  args = ["-y", "@drawio/mcp"]
  ```
- **GitHub Copilot in VS Code:** in `.vscode/mcp.json`:
  ```json
  { "servers": { "drawio": { "command": "npx", "args": ["-y", "@drawio/mcp"] } } }
  ```
- **OpenCode:** in `opencode.json`:
  ```json
  { "mcp": { "drawio": { "type": "local", "command": ["npx", "-y", "@drawio/mcp"], "enabled": true } } }
  ```
- **Claude desktop:** in `claude_desktop_config.json`:
  ```json
  { "mcpServers": { "drawio": { "command": "npx", "args": ["-y", "@drawio/mcp"] } } }
  ```

Rules when registering it:

- If the configuration file already exists, add only the `drawio` entry and keep everything else. Save a backup copy first.
- A new session is needed afterwards, because open sessions do not load new servers.
- Confirm it is active by checking that its tools appear.
