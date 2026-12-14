"""Check native maintainer agents and capture Foundry CLI arguments offline."""

import argparse
from contextlib import redirect_stderr
from io import StringIO
from itertools import pairwise
from pathlib import Path
import runpy
import sys
import tomllib
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
FOUNDRY_CONFIG = ROOT / "templates/foundry/generalized/.codex"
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
CHAT_ROLES = ("planner", "architect")
RETIRED_ROLES = ("builder", "reviewer")
BRIEF = "Check the assigned batch.\nReport findings."


def expect(label, actual, expected):
    if actual != expected:
        raise SystemExit(f"{label}: expected {expected!r}, got {actual!r}")


def profile(path, effort, limit, upgrade):
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    for key, default in (("model", MODEL), ("model_reasoning_effort", effort), (COMPACTION, limit)):
        value = data.get(key)
        if key == COMPACTION:
            if type(value) is not int or value <= 0:
                raise SystemExit(f"{path}: {key} must be a positive integer")
        elif not isinstance(value, str) or not value.strip():
            raise SystemExit(f"{path}: missing {key}")
        if upgrade:
            if value != default:
                print(f"Check local setting {path.name}: {key} = {value!r}")
        else:
            expect(f"{path} {key}", value, default)
    return data


def launch(script, role):
    with patch.object(sys, "argv", [str(script), role, BRIEF]), patch("os.execvp") as execute:
        try:
            runpy.run_path(str(script), run_name="__main__")
        except SystemExit:
            execute.assert_not_called()
            raise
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
    # Keep a setting example in the synthetic brief to catch accidental option parsing.
    instructions = f"{COMPACTION}=112000\nCheck the local threshold."
    load = tomllib.load

    def settings(stream):
        data = load(stream)
        data["developer_instructions"] = instructions
        if override is None:
            data.pop(COMPACTION, None)
        else:
            data[COMPACTION] = override
        return data

    role = "reviewer-routine"
    with patch("tomllib.load", settings):
        override = 160000
        argv = launch(launcher, role)
        expect(f"{role} brief", argv[-2:], ["--", instructions + "\n" + BRIEF])
        limits = [value for flag, value in pairwise(argv[:-2])
                  if flag == "-c" and value.startswith(f"{COMPACTION}=")]
        expect(f"{role} compaction", limits, [f"{COMPACTION}={override}"])
        for override in (None, 0, -1, True, "160000"):
            expect_rejection(launcher, role)


def check_reviewer_sandbox(launcher):
    # A missing or misconfigured review sandbox must never start a writable session.
    load = tomllib.load

    def settings(stream):
        data = load(stream)
        if Path(stream.name).name == "reviewer-routine.config.toml":
            if mode is None:
                data.pop("sandbox_mode", None)
            else:
                data["sandbox_mode"] = mode
        return data

    with patch("tomllib.load", settings):
        for mode in (None, "workspace-write"):
            expect_rejection(launcher, "reviewer-routine")


def check_maintainer(config, project):
    if project.get("features", {}).get("multi_agent", True) is not True:
        raise SystemExit(f"{config}/config.toml: features.multi_agent must not disable native agents")
    if project.get("agents", {}).get("enabled", True) is not True:
        raise SystemExit(f"{config}/config.toml: native agents disabled")
    for path in (config / "run-role.py", config / "role-defaults.toml"):
        if path.exists() or path.is_symlink():
            raise SystemExit(f"{path}: retired maintainer CLI file")
    roles = config / "roles"
    expect(roles, list(roles.glob("*.toml")), [])

    agents = config / "agents"
    expect(agents, {p.name for p in agents.glob("*.toml")}, {f"{role}.toml" for role in DELEGATED})
    seen = {"description": {}, "developer_instructions": {}}
    for role, effort in DELEGATED.items():
        path = agents / f"{role}.toml"
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        expect(f"{path} fields", set(data), {"name", "model", "model_reasoning_effort", *seen})
        expect(f"{path} name", data["name"], role)
        expect(f"{path} model", data["model"], MODEL)
        expect(f"{path} model_reasoning_effort", data["model_reasoning_effort"], effort)
        for key, owners in seen.items():
            value = data[key]
            if not isinstance(value, str) or not value.strip():
                raise SystemExit(f"{path}: missing {key}")
            text = " ".join(value.split()).casefold()
            if text in owners:
                raise SystemExit(f"{path}: {key} duplicates {owners[text]}")
            owners[text] = role
    print(f"PASS {ROOT}: {len(DELEGATED)} native maintainer agents, no CLI roles")


def check_foundry(root, upgrade):
    config = root / ".codex"
    launcher = config / "run-role.py"
    # Only the supplied launcher is known to dispatch solely through os.execvp.
    supported = FOUNDRY_CONFIG / "run-role.py"
    if launcher.read_text(encoding="utf-8") != supported.read_text(encoding="utf-8"):
        raise SystemExit(f"{launcher}: unsupported launcher, compare with {supported} before checking")
    cli_roles = DELEGATED.copy()
    rejected = RETIRED_ROLES + CHAT_ROLES
    if upgrade:
        for path in sorted((config / "roles").glob("*.config.toml")):
            role = path.name.removesuffix(".config.toml")
            if role in CHAT_ROLES:
                raise SystemExit(f"{path}: chat-only role, reconcile local settings before retiring the profile")
            if role in RETIRED_ROLES:
                raise SystemExit(
                    f"{path}: retired untiered role {role!r}. Preserve local instructions and migrate "
                    f"callers to a tiered {role} before retiring the profile. "
                    "See templates/foundry/generalized/SETUP.md#update-workflows-and-roles"
                )
            if role not in cli_roles:
                print(f"Check local role {role}")
                cli_roles[role] = None

    for folder, names in [
        ("roles", {f"{role}.config.toml" for role in cli_roles}),
        ("agents", set()),
    ]:
        directory = config / folder
        pattern = "*.config.toml" if upgrade and folder == "roles" else "*.toml"
        expect(directory, {p.name for p in directory.glob(pattern)}, names)

    for role, effort in cli_roles.items():
        path = config / "roles" / f"{role}.config.toml"
        cli = profile(path, effort, DELEGATED_CLI_LIMIT, upgrade)
        limit = cli[COMPACTION]

        instructions = cli.get("developer_instructions", "")
        if not isinstance(instructions, str) or not instructions.strip():
            raise SystemExit(f"{path}: missing instructions")
        if upgrade and role in DELEGATED:
            supplied = FOUNDRY_CONFIG / "roles" / path.name
            template_profile = tomllib.loads(supplied.read_text(encoding="utf-8"))
            if instructions != template_profile["developer_instructions"]:
                print(f"Check local instructions {path}: developer_instructions differ from the template")
        brief = instructions + "\n" + BRIEF
        sandbox = cli.get("sandbox_mode")
        if role in DELEGATED or role.startswith("reviewer-"):
            expected = "read-only" if role.startswith("reviewer-") else "workspace-write"
            expect(f"{path} sandbox", sandbox, expected)
        elif sandbox not in ("read-only", "workspace-write"):
            raise SystemExit(f"{path}: missing or unsupported sandbox")
        else:
            print(f"Check local permissions {role}: {sandbox}")
        command = ["codex", "exec", "-s", sandbox, "-C", str(root), "-m", cli["model"],
                   "-c", f"model_reasoning_effort={cli['model_reasoning_effort']}",
                   "-c", f"{COMPACTION}={limit}", "--", brief]
        expect(f"{launcher} {role}", launch(launcher, role), command)

    check_reviewer_sandbox(launcher)
    for role in rejected:
        expect_rejection(launcher, role)
    check_compaction(launcher)
    print(f"PASS {root}: {len(cli_roles)} CLI roles, no native agents, "
          f"rejected CLI names: {', '.join(rejected)}")


def check(root, upgrade=False):
    if root == ROOT and upgrade:
        raise SystemExit("--upgrade requires a Foundry package checkout")
    config = root / ".codex"
    project = profile(config / "config.toml", "high", MAIN_CHAT_LIMIT, upgrade)
    registrations = [name for name, value in project.get("agents", {}).items() if isinstance(value, dict)]
    if registrations:
        raise SystemExit(f"{config}/config.toml: native agent registrations: {registrations}")
    if root == ROOT:
        check_maintainer(config, project)
    else:
        check_foundry(root, upgrade)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="*", type=Path, help="Trusted checkout or installation roots")
    parser.add_argument("--upgrade", action="store_true",
                        help="Check an upgraded Foundry package and report local roles, settings and instructions")
    args = parser.parse_args()
    if args.upgrade and not args.roots:
        parser.error("--upgrade requires a trusted Foundry package path")
    for project in args.roots or [ROOT, ROOT / "templates/foundry/generalized"]:
        check(project.resolve(), args.upgrade)
