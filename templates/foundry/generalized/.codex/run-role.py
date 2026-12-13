"""Start a project architect chat or a delegated Codex batch from its checkout."""

import argparse
import os
from pathlib import Path
import tomllib


config_dir = Path(__file__).resolve().parent
profiles = config_dir / "roles"
parser = argparse.ArgumentParser(description=__doc__)
delegated = [f"{role}-{tier}" for role in ("builder", "reviewer")
             for tier in ("routine", "standard", "difficult")]
parser.add_argument("role", choices=["architect", *delegated])
parser.add_argument("brief")
args = parser.parse_args()

with (profiles / f"{args.role}.config.toml").open("rb") as stream:
    profile = tomllib.load(stream)

command = ["codex"]
brief = profile["developer_instructions"] + "\n" + args.brief
if args.role != "architect":
    sandbox = "read-only" if args.role.startswith("reviewer-") else "workspace-write"
    if profile.get("sandbox_mode") != sandbox:
        parser.error(f"{args.role} requires sandbox_mode = {sandbox!r}")
    command.extend(["exec", "-s", sandbox])

command.extend(["-C", str(config_dir.parent), "-m", profile["model"],
                "-c", f"model_reasoning_effort={profile['model_reasoning_effort']}",
                "-c", f"model_auto_compact_token_limit={profile['model_auto_compact_token_limit']}",
                "--", brief])
os.execvp("codex", command)
