# mcp-config-generator-lite

Minimal, zero-dependency Python CLI utility using the Python standard library (`json`, `argparse`) to generate clean Model Context Protocol (`mcpServers`) JSON entries for `claude_desktop_config.json` and compatible MCP clients.

> **Need visual server presets, environment variable forms & one-click JSON export?**  
> Try the zero-install browser interface on **[AIANDIA MCP Configuration Generator](https://www.aiandia.com/en/applications/generateur-configuration-mcp/)**.

## Quick Start

```bash
python generate_mcp_config.py --name filesystem --command npx --args "-y,@modelcontextprotocol/server-filesystem,/workspace"
