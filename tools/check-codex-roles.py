"""Check native Codex agent profiles offline, without starting agents or running project code."""

import argparse
from pathlib import Path, PureWindowsPath
import tomllib


ROOT = Path(__file__).resolve().parents[1]
FOUNDRY = ROOT / "templates/foundry/generalized"
MODEL = "gpt-6.3-astra"
COMPACTION = "model_auto_compact_token_limit"
TIERED = {
    "builder-routine": "low",
    "builder-standard": "medium",
    "builder-difficult": "high",
    "reviewer-routine": "low",
    "reviewer-standard": "medium",
    "reviewer-difficult": "xhigh",
}
FOUNDRY_ROLES = {**TIERED, "architecture-designer": "xhigh", "consulting-architect": "xhigh"}
RESERVED = {"planner", "architect", "builder", "reviewer"}
GUIDANCE = ("description", "developer_instructions")
MAIN_DEFAULTS = {"model": MODEL, "model_reasoning_effort": "high", COMPACTION: 192000}
AGENT_FIELDS = {"name", *GUIDANCE, "model", "model_reasoning_effort"}
LOCAL_FIELDS = {"model_reasoning_summary", "model_verbosity", "features", "skills"}
DISABLE_ONLY = {"shell_tool", "apps", "plugins", "memories", "request_permissions_tool"}


def read(path):
    if path.is_symlink() or not path.is_file():
        raise SystemExit(f"{path}: expected a regular local TOML file")
    try:
        with path.open("rb") as stream:
            return tomllib.load(stream)
    except (OSError, ValueError) as error:
        raise SystemExit(f"{path}: {error}") from None


def table(path, data, key):
    value = data.get(key, {})
    if not isinstance(value, dict):
        raise SystemExit(f"{path}: expected a {key} table")
    return value


def required_text(path, data, key):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise SystemExit(f"{path}: expected nonempty {key}")
    return value


def check_settings(path, data, defaults, upgrade):
    for key, default in defaults.items():
        if key == COMPACTION:
            value = data.get(key)
            if type(value) is not int or value <= 0:
                raise SystemExit(f"{path}: {key} must be a positive integer")
        else:
            value = required_text(path, data, key)
        if value != default:
            if not upgrade:
                raise SystemExit(f"{path}: expected {key} = {default!r}, got {value!r}")
            print(f"Check local setting {path}: {key} = {value!r}")


def check_project(config, upgrade):
    path = config / "config.toml"
    project = read(path)
    features = table(path, project, "features")
    agents = table(path, project, "agents")
    if features.get("multi_agent", True) is not True or agents.get("enabled", True) is not True:
        raise SystemExit(f"{path}: native agents disabled, check features.multi_agent and agents.enabled")
    registrations = [name for name, value in agents.items() if isinstance(value, dict)]
    if registrations:
        raise SystemExit(f"{path}: reconcile legacy agent registrations {registrations}")
    check_settings(path, project, MAIN_DEFAULTS, upgrade)

    for path in (config / "run-role.py", config / "role-defaults.toml"):
        if path.exists() or path.is_symlink():
            raise SystemExit(f"{path}: reconcile retired CLI file and its callers")
    legacy_names = RESERVED | FOUNDRY_ROLES.keys() | {"role-defaults"}
    for path in sorted((config / "roles").glob("*.toml")):
        if not upgrade or path.name.endswith(".config.toml") or path.stem in legacy_names:
            raise SystemExit(f"{path}: reconcile legacy role and preserve local restrictions")


def check_local_fields(path, data):
    for key, value in table(path, data, "features").items():
        if key not in DISABLE_ONLY or value is not False:
            raise SystemExit(f"{path}: reconcile unsupported local features.{key}")
    skills = table(path, data, "skills")
    bundled = table(path, skills, "bundled")
    if (skills.keys() - {"config", "bundled", "include_instructions"}
            or skills.get("include_instructions", False) is not False
            or bundled.keys() - {"enabled"} or bundled.get("enabled", False) is not False):
        raise SystemExit(f"{path}: reconcile local skills settings, only reductions are supported")
    entries = skills.get("config", [])
    if not isinstance(entries, list):
        raise SystemExit(f"{path}: expected a skills.config array")
    for item in entries:
        if not isinstance(item, dict) or item.get("enabled") is not False:
            raise SystemExit(f"{path}: each skills.config entry must disable a skill")
        if set(item) == {"enabled", "name"}:
            required_text(path, item, "name")
        elif set(item) == {"enabled", "path"}:
            target = required_text(path, item, "path")
            # pathlib drops trailing directory markers such as "/.".
            paths = (Path(target), PureWindowsPath(target))
            if ("\0" in target or not target.endswith("SKILL.md")
                    or not any(p.is_absolute() and p.name == "SKILL.md" for p in paths)):
                raise SystemExit(f"{path}: skills.config requires an absolute path to SKILL.md")
        else:
            raise SystemExit(f"{path}: each skills.config entry needs exactly one name or path")
    for key in sorted(LOCAL_FIELDS.intersection(data)):
        if key not in ("features", "skills"):
            required_text(path, data, key)
        print(f"Check local setting {path}: {key}")


def check_agent(path, seen, roles, upgrade):
    if path.name.endswith(".config.toml") or path.stem.casefold() in RESERVED:
        raise SystemExit(f"{path}: reconcile retired profile and migrate its callers")
    data = read(path)
    for key, owners in seen.items():
        value = " ".join(required_text(path, data, key).split()).casefold()
        if value in owners and (key == "name" or not upgrade):
            raise SystemExit(f"{path}: {key} duplicates {owners[value]}")
        owners[value] = path.name

    role = data["name"]
    if role.strip().casefold() in RESERVED:
        raise SystemExit(f"{path}: {role!r} is a chat-only or retired untiered role")
    extra = data.keys() - AGENT_FIELDS
    if upgrade:
        extra -= LOCAL_FIELDS
        check_local_fields(path, data)
    if extra:
        raise SystemExit(f"{path}: reconcile unsupported agent fields {sorted(extra)}")

    if path.stem in roles:
        if path.stem != role:
            raise SystemExit(f"{path}: name {role!r} must match the supplied profile filename")
        check_settings(path, data, {"model": MODEL, "model_reasoning_effort": roles[role]}, upgrade)
        if roles is FOUNDRY_ROLES:
            template = read(FOUNDRY / ".codex/agents" / path.name)
            for key in GUIDANCE:
                if data[key] != template.get(key):
                    difference = f"{path}: {key} differs from the template"
                    if not upgrade:
                        raise SystemExit(difference)
                    print(f"Check local guidance {difference}")
    elif upgrade:
        print(f"Check local agent {path}: {role}")
        for key in ("model", "model_reasoning_effort"):
            if key in data:
                print(f"Check local setting {path}: {key} = {required_text(path, data, key)!r}")
    else:
        raise SystemExit(f"{path}: unexpected native agent")


def check_guard(config, upgrade):
    # Compare as data. Never load a receiving project's Python into the checker.
    guard = config / "check-assignment.py"
    if guard.is_symlink() or not guard.is_file():
        raise SystemExit(f"{guard}: expected a regular local assignment guard")
    try:
        differs = guard.read_bytes() != (FOUNDRY / ".codex" / guard.name).read_bytes()
    except OSError as error:
        raise SystemExit(f"{guard}: {error}") from None
    if differs:
        if not upgrade:
            raise SystemExit(f"{guard}: assignment guard differs from the template")
        print(f"Check local assignment guard {guard}")


def check(root, upgrade=False, maintainer=False, *, report=True):
    if (root == ROOT or maintainer) and upgrade:
        raise SystemExit("--upgrade requires a Foundry package checkout")
    if maintainer and root != ROOT:
        # Validate the reference inventory too, including additional or retired launch roles.
        check(ROOT, report=False)
    roles = TIERED if root == ROOT or maintainer else FOUNDRY_ROLES
    config = root / ".codex"
    for folder in (config, config / "agents", config / "roles"):
        if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
            raise SystemExit(f"{folder}: expected a local directory")
    if roles is FOUNDRY_ROLES:
        check_guard(config, upgrade)
    check_project(config, upgrade)
    agents = config / "agents"
    paths = sorted(agents.glob("*.toml"))
    missing = {f"{role}.toml" for role in roles} - {path.name for path in paths}
    if missing:
        raise SystemExit(f"{agents}: missing native profiles {sorted(missing)}")

    seen = {key: {} for key in ("name", *GUIDANCE)}
    for path in paths:
        check_agent(path, seen, roles, upgrade)
    if maintainer and root != ROOT:
        # The trusted maintainer checkout supplies the reference. Never run target code.
        for path in [config / "config.toml", *paths]:
            reference = ROOT / path.relative_to(root)
            if (reference.parent.is_symlink() or (ROOT / ".codex").is_symlink()
                    or reference.is_symlink() or not reference.is_file()
                    or path.read_bytes() != reference.read_bytes()):
                raise SystemExit(f"{path}: differs from the trusted maintainer checkout")
    if report:
        print(f"PASS {root}: {len(paths)} native agent profiles, no CLI roles")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="*", type=Path, help="This maintainer checkout or Foundry installation roots")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--maintainer", action="store_true",
                      help="Check explicit maintainer roots against this trusted six-role checkout")
    mode.add_argument("--upgrade", action="store_true",
                      help="Check an upgraded Foundry package and report local agents, settings and guidance")
    args = parser.parse_args()
    if args.upgrade and not args.roots:
        parser.error("--upgrade requires a Foundry package path")
    if args.maintainer and not args.roots:
        parser.error("--maintainer requires a physical maintainer checkout path")
    for project in args.roots or [ROOT, FOUNDRY]:
        if args.maintainer and (not project.is_absolute() or ".." in project.parts
                                or any(p.is_symlink() for p in (*reversed(project.parents), project))):
            parser.error("--maintainer requires an absolute physical path")
        try:
            check(project.resolve(), args.upgrade, args.maintainer)
        except OSError as error:
            parser.error(str(error))
