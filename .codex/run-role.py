"""Start a delegated Codex batch from its checkout."""

import argparse
import os
from pathlib import Path
import tomllib


config_dir = Path(__file__).resolve().parent
profiles = config_dir / "roles"
parser = argparse.ArgumentParser(description=__doc__)
roles = [f"{role}-{tier}" for role in ("builder", "reviewer")
         for tier in ("routine", "standard", "difficult")]
parser.add_argument("role", choices=roles)
parser.add_argument("brief")
args = parser.parse_args()

with (profiles / f"{args.role}.config.toml").open("rb") as stream:
    profile = tomllib.load(stream)

with (config_dir / "agents" / f"{args.role}.toml").open("rb") as stream:
    agent = tomllib.load(stream)

brief = agent["developer_instructions"] + "\n" + args.brief
command = ["codex", "exec", "-s", profile.get("sandbox_mode", "workspace-write"),
           "-C", str(config_dir.parent), "-m", profile["model"],
           "-c", f"model_reasoning_effort={profile['model_reasoning_effort']}",
           "-c", f"model_auto_compact_token_limit={profile['model_auto_compact_token_limit']}",
           "--", brief]
os.execvp("codex", command)
