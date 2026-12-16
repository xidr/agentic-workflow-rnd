"""Exercise fresh and upgrade role checks on copies of the supplied profiles."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
FOUNDRY = ROOT / "templates/foundry/generalized"


def run(*args, rejected=None, notice=None):
    cmd = [sys.executable, "-I", ROOT / "tools/check-codex-roles.py", *args]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if rejected:
        if result.returncode == 0 or rejected not in result.stderr or "Traceback" in result.stderr:
            raise AssertionError((cmd, result))
    elif result.returncode or (notice and notice not in result.stdout):
        raise AssertionError((cmd, result))


def exercise(stage):
    shutil.copytree(FOUNDRY / ".codex", stage / ".codex")
    agents = stage / ".codex/agents"
    run(stage)
    run("--upgrade", stage)
    for name, restriction in (
        ("architecture-designer", "Accept proposals only for the main Architect."),
        ("reviewer-standard", "Always require a Planner diff."),
        ("builder-difficult", "Do not touch stored data."),
    ):
        profile = agents / f"{name}.toml"
        original = profile.read_text()
        start = 'developer_instructions = """\n'
        if start not in original:
            raise AssertionError(f"Expected multiline guidance in {profile}")
        profile.write_text(original.replace(start, start + restriction + "\n"))
        run(stage, rejected="developer_instructions differs")
        run("--upgrade", stage, notice="developer_instructions differs")
        profile.write_text(original)

    designer = agents / "architecture-designer.toml"
    original = designer.read_text()
    designer.write_text(original.replace('"xhigh"', '"high"'))
    run(stage, rejected="model_reasoning_effort")
    run("--upgrade", stage, notice="model_reasoning_effort")
    designer.write_text(original + "\n[features]\nshell_tool = false\n")
    run("--upgrade", stage, notice="features")
    designer.rename(stage / "held.toml")
    run(stage, rejected="missing native profiles")
    run("--upgrade", stage, rejected="missing native profiles")
    designer.write_text(original)
    local = agents / "local.toml"
    local.write_text('name = "Orchestrator"\ndescription = "Local role"\n'
                     'developer_instructions = "Read local guidance."\n')
    run(stage, rejected="unexpected native agent")
    run("--upgrade", stage, notice="Check local agent")
    local.write_text('name = "builder-standard"\n')
    run("--upgrade", stage, rejected="duplicates")
    print("PASS fresh role comparison and upgrade notices")


if __name__ == "__main__":
    run(ROOT, notice="6 native agent profiles")
    with tempfile.TemporaryDirectory() as directory:
        exercise(Path(directory))
