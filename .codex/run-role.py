"""Start a delegated Codex CLI batch from its checkout."""

import argparse
import os
from pathlib import Path
import tomllib


config_dir = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
roles = [f"{role}-{tier}" for role in ("builder", "reviewer")
         for tier in ("routine", "standard", "difficult")]
parser.add_argument("role", choices=roles)
parser.add_argument("brief")
args = parser.parse_args()

with (config_dir / "role-defaults.toml").open("rb") as stream:
    defaults = tomllib.load(stream)
with (config_dir / "roles" / f"{args.role}.config.toml").open("rb") as stream:
    profile = tomllib.load(stream)

key = "model_auto_compact_token_limit"
limit = profile.get(key, defaults[key])
if type(limit) is not int or limit <= 0:
    parser.error(f"{key} must be a positive integer")

sandbox = "read-only" if args.role.startswith("reviewer-") else "workspace-write"
if profile.get("sandbox_mode") != sandbox:
    parser.error(f"{args.role} requires sandbox_mode = {sandbox!r}")

brief = profile["developer_instructions"] + "\n" + args.brief
command = ["codex", "exec", "-s", sandbox, "-C", str(config_dir.parent), "-m", profile["model"],
           "-c", f"model_reasoning_effort={profile['model_reasoning_effort']}",
           "-c", f"{key}={limit}", "--", brief]
os.execvp("codex", command)
