"""Verify maintainer and Foundry Codex settings and capture launcher arguments offline."""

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
COMPACTION = "model_auto_compact_token_limit"
MAIN_CHAT_LIMIT = 192000
DELEGATED_CLI_LIMIT = 128000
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


def profile(path, effort):
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    expect(f"{path} model", data.get("model"), MODEL)
    expect(f"{path} reasoning", data.get("model_reasoning_effort"), effort)
    return data


def launch(script, role):
    with patch.object(sys, "argv", [str(script), role, BRIEF]), patch("os.execvp") as execute:
        runpy.run_path(str(script), run_name="__main__")
        execute.assert_called_once()
        executable, argv = execute.call_args.args
        expect(f"{script} executable", executable, "codex")
        return argv


def expect_rejection(script, role):
    with redirect_stderr(StringIO()):
        try:
            launch(script, role)
        except SystemExit as error:
            expect(f"{script} rejected {role}", error.code, 2)
        else:
            raise SystemExit(f"{script} accepted {role}")


def check_compaction(launcher):
    # Vary just the compaction fields in memory so read-only reviewers can run this check.
    load = tomllib.load

    def settings(stream):
        data = load(stream)
        if Path(stream.name).name == "role-defaults.toml":
            data[COMPACTION] = 96000
        elif override is None:
            data.pop(COMPACTION, None)
        else:
            data[COMPACTION] = override
        return data

    role = "reviewer-routine"
    with patch("tomllib.load", settings):
        for override in (None, 160000):
            argv = launch(launcher, role)
            limits = [arg for arg in argv if arg.startswith(f"{COMPACTION}=")]
            expect(f"{role} compaction", limits, [f"{COMPACTION}={override or 96000}"])
        for override in (0, -1, True, "160000"):
            expect_rejection(launcher, role)


def check(root):
    maintainer = root == ROOT
    config = root / ".codex"
    launcher = config / "run-role.py"
    planner = profile(config / "config.toml", "high")
    expect(f"{config} planner compaction", planner.get(COMPACTION), MAIN_CHAT_LIMIT)
    cli_roles = DELEGATED.copy()
    rejected = ["reviewer"]
    if maintainer:
        defaults = config / "role-defaults.toml"
        role_limit = tomllib.loads(defaults.read_text(encoding="utf-8")).get(COMPACTION)
        expect(f"{defaults} compaction", role_limit, DELEGATED_CLI_LIMIT)
        rejected.append("architect")
    else:
        cli_roles["architect"] = "xhigh"
    native_roles = {} if maintainer else DELEGATED

    for folder, names in [
        ("roles", {f"{role}.config.toml" for role in cli_roles}),
        ("agents", {f"{role}.toml" for role in native_roles}),
    ]:
        directory = config / folder
        expect(directory, {p.name for p in directory.glob("*.toml")}, names)

    for role, effort in cli_roles.items():
        path = config / "roles" / f"{role}.config.toml"
        cli = profile(path, effort)
        if maintainer:
            limit = cli.get(COMPACTION, role_limit)
            if type(limit) is not int or limit <= 0:
                raise SystemExit(f"{path}: {COMPACTION} must be a positive integer")
        else:
            limit = MAIN_CHAT_LIMIT if role == "architect" else DELEGATED_CLI_LIMIT
            expect(f"{path} compaction", cli.get(COMPACTION), limit)

        command = ["codex"]
        brief = BRIEF
        if role in DELEGATED:
            source, agent = path, cli
            if role in native_roles:
                source = config / "agents" / f"{role}.toml"
                agent = profile(source, effort)
                expect(source, agent.get("name"), role)
                expect(f"{source} inherits planner compaction", agent.get(COMPACTION), None)
            instructions = agent.get("developer_instructions", "")
            if not instructions.strip():
                raise SystemExit(f"{source}: missing instructions")
            brief = instructions + "\n" + BRIEF
            sandbox = "read-only" if role.startswith("reviewer-") else "workspace-write"
            mode = cli.get("sandbox_mode", None if maintainer else "workspace-write")
            expect(f"{path} sandbox", mode, sandbox)
            command.extend(["exec", "-s", sandbox])
        command.extend(["-C", str(root), "-m", MODEL,
                        "-c", f"model_reasoning_effort={effort}",
                        "-c", f"{COMPACTION}={limit}", "--", brief])
        expect(f"{launcher} {role}", launch(launcher, role), command)

    for role in rejected:
        expect_rejection(launcher, role)
    if maintainer:
        check_compaction(launcher)
    print(f"PASS {root}: planner, {len(cli_roles)} CLI roles, {len(native_roles)} native agents, "
          f"rejected {', '.join(rejected)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="*", type=Path, help="Trusted checkout or installation roots")
    args = parser.parse_args()
    for project in args.roots or [ROOT, ROOT / "templates/foundry/generalized"]:
        check(project.resolve())
