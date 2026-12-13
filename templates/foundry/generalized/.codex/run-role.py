"""Start a project architect chat or a delegated Codex batch from its checkout."""

import argparse
import os
from pathlib import Path
import tomllib


config_dir = Path(__file__).resolve().parent
profiles = config_dir / "roles"
parser = argparse.ArgumentParser(description=__doc__)
roles = {p.name.removesuffix(".config.toml") for p in profiles.glob("*.config.toml")}
parser.add_argument("role", choices=sorted(roles - {"builder", "reviewer"}))
parser.add_argument("brief")
args = parser.parse_args()

with (profiles / f"{args.role}.config.toml").open("rb") as stream:
    profile = tomllib.load(stream)

instructions = profile.get("developer_instructions")
if not isinstance(instructions, str) or not instructions.strip():
    parser.error(f"{args.role} requires developer_instructions in its CLI profile")

command = ["codex"]
brief = instructions + "\n" + args.brief
if args.role != "architect":
    command.append("exec")
sandbox = profile.get("sandbox_mode")
if args.role != "architect" or sandbox is not None:
    if sandbox not in ("read-only", "workspace-write"):
        parser.error(f"{args.role} requires an explicit read-only or workspace-write sandbox")
    if args.role.startswith("reviewer-") and sandbox != "read-only":
        parser.error(f"{args.role} requires a read-only sandbox")
    if args.role in {"builder-routine", "builder-standard", "builder-difficult"} and sandbox != "workspace-write":
        parser.error(f"{args.role} requires a workspace-write sandbox")
    command.extend(["-s", sandbox])

command.extend(["-C", str(config_dir.parent), "-m", profile["model"],
                "-c", f"model_reasoning_effort={profile['model_reasoning_effort']}",
                "-c", f"model_auto_compact_token_limit={profile['model_auto_compact_token_limit']}",
                "--", brief])
os.execvp("codex", command)
