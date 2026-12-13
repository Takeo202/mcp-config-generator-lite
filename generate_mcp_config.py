#!/usr/bin/env python3
"""Minimal zero-dependency CLI to generate an MCP server JSON configuration."""

import argparse
import json


def parse_env_pairs(env_items: list[str]) -> dict[str, str]:
    env_map: dict[str, str] = {}
    for item in env_items:
        if "=" in item:
            key, val = item.split("=", 1)
            key = key.strip()
            if key:
                env_map[key] = val.strip()
    return env_map


def build_mcp_config(
    server_name: str,
    command: str,
    args: list[str] | None = None,
    env_items: list[str] | None = None,
) -> dict[str, object]:
    name = server_name.strip() or "custom-mcp"
    entry: dict[str, object] = {
        "command": command.strip(),
        "args": [a.strip() for a in (args or []) if a.strip()],
    }
    env_map = parse_env_pairs(env_items or [])
    if env_map:
        entry["env"] = env_map

    return {
        "mcpServers": {
            name: entry,
        }
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a clean mcpServers configuration block for MCP clients."
    )
    parser.add_argument("--name", default="filesystem", help="MCP server key name (default: filesystem)")
    parser.add_argument("--command", default="npx", help="Executable command (default: npx)")
    parser.add_argument(
        "--args",
        default="",
        help="Comma-separated arguments (e.g. -y,@modelcontextprotocol/server-filesystem,/tmp)",
    )
    parser.add_argument(
        "--env",
        action="append",
        default=[],
        help="Environment variable as KEY=VALUE (repeatable)",
    )
    parser.add_argument("-o", "--output", default="", help="Optional output file path")
    args = parser.parse_args()

    arg_list = [part.strip() for part in args.args.split(",") if part.strip()] if args.args else []
    config = build_mcp_config(
        server_name=args.name,
        command=args.command,
        args=arg_list,
        env_items=args.env,
    )
    rendered = json.dumps(config, indent=2) + "\n"

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(rendered)
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
