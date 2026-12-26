#!/usr/bin/env python3
"""
quickenv - load .env and run a command
Usage: quickenv [--file FILE] [--export] command [args...]
"""

import argparse
import os
import sys
import subprocess
from pathlib import Path


def parse_env_file(path: Path) -> dict:
    env = {}
    if not path.exists():
        return env

    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key:
                env[key] = value
    return env


def main():
    parser = argparse.ArgumentParser(
        description="Load .env file and run a command with those variables"
    )
    parser.add_argument(
        "-f", "--file",
        default=".env",
        help="Path to .env file (default: .env)"
    )
    parser.add_argument(
        "--export",
        action="store_true",
        help="Print export statements instead of running a command"
    )
    parser.add_argument(
        "command",
        nargs=argparse.REMAINDER,
        help="Command to run"
    )

    args = parser.parse_args()
    env_path = Path(args.file)
    extra = parse_env_file(env_path)

    if args.export:
        for k, v in extra.items():
            # basic shell-safe quoting
            print(f'export {k}="{v}"')
        return 0

    if not args.command:
        parser.error("No command given. Example: quickenv python app.py")

    # merge with current environment (current wins if conflict? no — .env overrides)
    new_env = os.environ.copy()
    new_env.update(extra)

    try:
        result = subprocess.run(args.command, env=new_env)
        return result.returncode
    except FileNotFoundError:
        print(f"Command not found: {args.command[0]}", file=sys.stderr)
        return 127


if __name__ == "__main__":
    sys.exit(main())
