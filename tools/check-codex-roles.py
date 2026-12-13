"""Verify the shared Codex role settings and capture launcher arguments offline."""

import argparse
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
import runpy
import sys
import tomllib
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
MODEL = "gpt-6.3-astra"
LIMIT = 128000
DELEGATED = {
    "builder-routine": "low",
    "builder-standard": "medium",
    "builder-difficult": "high",
    "reviewer-routine": "low",
    "reviewer-standard": "medium",
    "reviewer-difficult": "xhigh",
}
BRIEF = "Check the assigned batch.\nReport findings."


def expect(label, actual, expected):
    if actual != expected:
        raise SystemExit(f"{label}: expected {expected!r}, got {actual!r}")


def profile(path, effort, *, native=False):
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    expect(f"{path} model", data.get("model"), MODEL)
    expect(f"{path} reasoning", data.get("model_reasoning_effort"), effort)
    # Native agents inherit the project limit unless explicitly overridden.
    limit = data.get("model_auto_compact_token_limit", LIMIT if native else None)
    expect(f"{path} compaction", limit, LIMIT)
    return data


def launch(script, role):
    with patch.object(sys, "argv", [str(script), role, BRIEF]), patch("os.execvp") as execute:
        runpy.run_path(str(script), run_name="__main__")
        execute.assert_called_once()
        executable, argv = execute.call_args.args
        expect(f"{script} executable", executable, "codex")
        return argv


def check(root):
    config = root / ".codex"
    launcher = config / "run-role.py"
    profile(config / "config.toml", "high")
    cli_roles = DELEGATED.copy()
    rejected = ["reviewer"]
    if root == ROOT:
        rejected.append("architect")
    else:
        cli_roles["architect"] = "xhigh"

    for folder, names in [
        ("roles", {f"{role}.config.toml" for role in cli_roles}),
        ("agents", {f"{role}.toml" for role in DELEGATED}),
    ]:
        directory = config / folder
        expect(directory, {p.name for p in directory.glob("*.toml")}, names)

    for role, effort in cli_roles.items():
        path = config / "roles" / f"{role}.config.toml"
        cli = profile(path, effort)
        command = ["codex"]
        brief = BRIEF
        if role in DELEGATED:
            agent_path = config / "agents" / f"{role}.toml"
            agent = profile(agent_path, effort, native=True)
            expect(agent_path, agent.get("name"), role)
            instructions = agent.get("developer_instructions", "")
            if not instructions.strip():
                raise SystemExit(f"{agent_path}: missing instructions")
            brief = instructions + "\n" + BRIEF
            sandbox = "read-only" if role.startswith("reviewer-") else "workspace-write"
            expect(f"{path} sandbox", cli.get("sandbox_mode", "workspace-write"), sandbox)
            command.extend(["exec", "-s", sandbox])
        command.extend(["-C", str(root), "-m", MODEL,
                        "-c", f"model_reasoning_effort={effort}",
                        "-c", f"model_auto_compact_token_limit={LIMIT}", "--", brief])
        expect(f"{launcher} {role}", launch(launcher, role), command)

    for role in rejected:
        with redirect_stderr(StringIO()):
            try:
                launch(launcher, role)
            except SystemExit as error:
                expect(f"{launcher} rejected {role}", error.code, 2)
            else:
                raise SystemExit(f"{launcher} accepted {role}")
    print(f"PASS {root}: planner, {len(cli_roles)} CLI roles, {len(DELEGATED)} native agents, "
          f"rejected {', '.join(rejected)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="*", type=Path, help="Trusted checkout or installation roots")
    args = parser.parse_args()
    for project in args.roots or [ROOT, ROOT / "templates/foundry/generalized"]:
        check(project.resolve())
