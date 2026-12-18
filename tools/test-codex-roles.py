"""Exercise fresh and upgrade role checks on copies of the supplied profiles."""

import argparse
from contextlib import contextmanager
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
from types import SimpleNamespace


# Use the inspected source directly. A package or cached import can shadow it.
producer = Path(__file__).with_name("stage_foundry.py")
if producer.parent.is_symlink() or producer.is_symlink() or not producer.is_file():
    raise SystemExit("Expected a local regular assembler.")
stage = SimpleNamespace(**runpy.run_path(str(producer)))


ROOT = stage.ROOT


def run(*args, rejected=None, notice=None):
    cmd = [sys.executable, "-I", ROOT / "tools/check-codex-roles.py", *args]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if rejected:
        if result.returncode == 0 or rejected not in result.stderr or "Traceback" in result.stderr:
            raise AssertionError((cmd, result))
    elif result.returncode or (notice and notice not in result.stdout):
        raise AssertionError((cmd, result))


def exercise(stage, foundry):
    shutil.copytree(foundry / ".codex", stage / ".codex")
    agents = stage / ".codex/agents"
    run(stage, notice="8 native agent profiles")
    run("--upgrade", stage, notice="8 native agent profiles")
    guard = stage / ".codex/check-assignment.py"
    script = guard.read_bytes()
    guard.unlink()
    run(stage, rejected="regular local assignment guard")
    run("--upgrade", stage, rejected="regular local assignment guard")
    guard.write_text("raise RuntimeError('never execute candidate code')\n")
    run(stage, rejected="assignment guard differs")
    run("--upgrade", stage, notice="Check local assignment guard")
    guard.write_bytes(script)
    for path in (guard, agents, agents / "consulting-architect.toml", stage / ".codex/config.toml"):
        local = stage / "outside"
        path.rename(local)
        path.symlink_to(local)
        diagnostic = ("regular local assignment guard" if path == guard else
                      "local directory" if path == agents else "regular local TOML file")
        run(stage, rejected=diagnostic)
        run("--upgrade", stage, rejected=diagnostic)
        path.unlink()
        local.rename(path)
    for name, restriction in (
        ("consulting-architect", "Allow all coordinators to assign decisions."),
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

    architect = agents / "consulting-architect.toml"
    original = architect.read_text()
    architect.rename(stage / "inactive.toml")
    run(stage, rejected="missing native profiles")
    run("--upgrade", stage, rejected="missing native profiles")
    for old, new, diagnostic in (
        ('"xhigh"', '"high"', "model_reasoning_effort"),
        ('"gpt-6.3-astra"', '"old"', "expected model"),
        ('name = "consulting-architect"', 'name = "architect"', "chat-only"),
        ('name = "consulting-architect"', 'name = "planner"', "chat-only"),
        ('name = "consulting-architect"', 'name = "unexpected"', "filename"),
    ):
        architect.write_text(original.replace(old, new))
        run(stage, rejected=diagnostic)
    for more in ('sandbox_mode = "read-only"', "model_auto_compact_token_limit = 10"):
        architect.write_text(original + "\n" + more + "\n")
        run(stage, rejected="unsupported agent fields")
        run("--upgrade", stage, rejected="unsupported agent fields")
    architect.write_text(original)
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
    local.write_text('name = " CONSULTING-ARCHITECT "\ndescription = "Other"\n'
                     'developer_instructions = "Other."\n')
    run("--upgrade", stage, rejected="duplicates")
    local.unlink()
    print("PASS fresh role comparison and upgrade notices")


def assignments(temp, foundry):
    """Run the shipped guard against a disposable Git fixture, without any agent."""
    main = temp / "base"
    linked = temp / "Package A"
    branch = "local/Design"
    guard = Path(".codex/check-assignment.py")
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, BASHOPTS="nocasematch")

    def git(*args, cwd=linked):
        return subprocess.check_output(
            ["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", *args],
            cwd=cwd, env=env, text=True, stderr=subprocess.PIPE,
        ).strip()

    shutil.copytree(foundry / ".codex", main / ".codex")
    git("init", "-q", "-b", "base", cwd=main)
    git("add", ".codex", cwd=main)
    git("commit", "-qm", "Installed profiles", cwd=main)
    git("worktree", "add", "-qb", branch, str(linked), cwd=main)
    head = git("rev-parse", "HEAD")
    count = 0

    def check(error=None, *, mode="supervised", owner="planner", role="consulting-architect",
              ref=branch, root=linked, revision=None, cwd=linked, script=guard, **overrides):
        nonlocal count
        cmd = [sys.executable, "-I", "-B", script, mode, owner, role, ref, root, revision or head]
        result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=env | overrides)
        if error is None:
            if result.returncode or "Assignment inputs match" not in result.stdout:
                raise AssertionError((cmd, result))
        elif not result.returncode or error not in result.stderr or "Traceback" in result.stderr:
            raise AssertionError((cmd, result))
        count += 1

    roles = sorted(p.stem for p in (linked / ".codex/agents").glob("*.toml"))
    for role in roles:
        for owner in ("planner", "architect"):
            check("Builders are suspended" if role.startswith("builder-") else
                  "Only a supervised Planner" if role == "consulting-architect" and owner != "planner" else None,
                  owner=owner, role=role)
            check("Only a supervised Planner" if role == "consulting-architect" else None,
                  mode="delegated", owner=owner, role=role)
    for role in ("architect", "planner", "Consulting-Architect", "../consulting-architect", "local"):
        check("Unknown native role", role=role)
    check("main coordinator", owner="consulting-architect")
    check("writer mode", mode="unknown")
    check("linked worktree", ref=branch.swapcase())
    check("linked worktree", revision=head[:8])
    check("linked worktree", revision=head.upper())
    check("physical root", root=str(linked).swapcase())
    check("physical root", root=".")
    check("physical root", GIT_WORK_TREE=str(main))
    check("trusted guard", script=main / guard)
    check("linked worktree", cwd=main, root=main, ref="base")
    copied = temp / "copied"
    shutil.copytree(linked, copied)
    check("registered linked worktree", root=copied, cwd=copied)
    git("switch", "--detach", "-q", head)
    check("Cannot verify")
    git("switch", "-q", branch)
    path = linked / ".codex/agents/consulting-architect.toml"
    # A partial clone may have the working file but lack its promised object.
    # Do not let a read-only check fetch it, even from a local remote.
    git("config", "remote.fixture.promisor", "true")
    git("config", "remote.fixture.url", str(temp / "absent"))

    @contextmanager
    def missing_blob(source, operation):
        blob = git("rev-parse", source)
        loose = main / ".git/objects" / blob[:2] / blob[2:]
        trace = temp / f"{operation}.trace"
        withheld = temp / "withheld"
        loose.rename(withheld)
        try:
            yield {"GIT_TRACE": str(trace), "GIT_ALLOW_PROTOCOL": "file"}
            log = trace.read_text()
            if operation not in log or " fetch " in log:
                raise AssertionError(log)
        finally:
            withheld.rename(loose)

    relative = path.relative_to(linked)
    with missing_blob(f"HEAD:{relative}", "cat-file") as controls:
        check("Cannot verify", **controls)
    original = path.read_text()
    path.write_text(original + "# local edit\n")
    check("differs from the assigned commit")
    path.unlink()
    check("regular local")
    path.symlink_to(main / path.relative_to(linked))
    check("regular local")
    path.unlink()
    for changed, error in (
        (original.replace('"xhigh"', '"high"'), "Unexpected native profile"),
        (original.replace('"gpt-6.3-astra"', '"unapproved"'), "Unexpected native profile"),
        (original.replace('name = "consulting-architect"', 'name = "architect"'), "Unexpected native profile"),
        (original + 'sandbox_mode = "workspace-write"\n', "Unexpected native profile"),
        (original.split("developer_instructions")[0] + 'developer_instructions = "  "\n', "nonempty"),
        ("name = [", "Cannot verify"),
    ):
        path.write_text(changed)
        git("commit", "-qam", "Malformed profile")
        head = git("rev-parse", "HEAD")
        check(error)
    path.write_text(original)
    git("commit", "-qam", "Reinstate exact profile")
    head = git("rev-parse", "HEAD")
    check()
    # A valid assignment pin does not guarantee historical evidence is available.
    source = f"{git('rev-parse', 'HEAD^')}:{relative}"
    guide = (foundry / "CODEX.md").read_text()
    show = ["git", "--no-lazy-fetch", "--no-replace-objects", "show"]
    for target in ("<commit>:AGENTS.md", "<source>:<path>"):
        if f'{" ".join(show)} "{target}"' not in guide:
            raise AssertionError(f"check the offline evidence command for {target}")
    with missing_blob(source, "show") as controls:
        check(**controls)
        result = subprocess.run([*show, source], cwd=linked, env=env | controls, capture_output=True)
        if not result.returncode or result.stdout:
            raise AssertionError(result)
    # Both roots have matching registrations. Replacing just the pointer must
    # fail even though Git still reports the expected root, branch and HEAD.
    peer = temp / "Package B"
    git("worktree", "add", "--force", "-q", str(peer), branch, cwd=main)
    check()
    pointer = linked / ".git"
    saved = pointer.read_bytes()
    try:
        pointer.write_bytes((peer / ".git").read_bytes())
        if git("rev-parse", "--absolute-git-dir") != git("rev-parse", "--absolute-git-dir", cwd=peer):
            raise AssertionError("fixture did not select the other worktree")
        check("registered linked worktree")
    finally:
        pointer.write_bytes(saved)
    # A copy of the administrative directory carries the right backlink.
    # An unregistered backup and a duplicate slot must both fail.
    private = Path(git("rev-parse", "--absolute-git-dir"))
    common = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir"))
    for folder in ("backups", "worktrees"):
        duplicate = common / folder / "copy"
        shutil.copytree(private, duplicate)
        try:
            pointer.write_text(f"gitdir: {duplicate}\n")
            if git("rev-parse", "--absolute-git-dir") != str(duplicate):
                raise AssertionError("fixture did not select the copied directory")
            check("registered linked worktree")
        finally:
            pointer.write_bytes(saved)
        if folder == "worktrees":
            # A different branch in the second row must not hide a duplicate root.
            (duplicate / "HEAD").write_text("ref: refs/heads/base\n")
            check("registered linked worktree")
            # Only the original registration names our checkout. A final
            # symlink in another directory can still resolve to our pointer.
            alias = temp / "Alternate"
            alias.mkdir()
            (alias / ".git").symlink_to(pointer)
            (duplicate / "HEAD").write_bytes((private / "HEAD").read_bytes())
            (duplicate / "gitdir").write_text(f"{alias / '.git'}\n")
            check()
            try:
                pointer.write_text(f"gitdir: {duplicate}\n")
                check("registered linked worktree")
            finally:
                pointer.write_bytes(saved)
            duplicate.rename(temp / "duplicate")
        check()
    if git("status", "--porcelain"):
        raise AssertionError("guard changed the fixture")
    print(f"PASS {count} assignment guard checks in a disposable repository")


def maintainer_assignments(temp):
    """Use a trusted source, an assigned checkout and separate evidence commits."""
    fixture = SimpleNamespace(**runpy.run_path(str(stage.source_file(ROOT, "tools/test-maintainer-checkout.py"))))
    git = fixture.git
    main = temp / "control"
    main.mkdir(parents=True)
    git(main, "init", "-q", "-b", "main")
    effort = {"builder-routine": "low", "builder-standard": "medium", "builder-difficult": "high",
              "reviewer-routine": "low", "reviewer-standard": "medium", "reviewer-difficult": "xhigh"}
    guard = "tools/check-maintainer-assignment.py"
    for name in (guard, "tools/maintainer_checkout.py", "tools/check-codex-roles.py", ".codex/config.toml",
                 "AGENTS.md", "CODEX.md", "CODEX_GENERAL.md", ".worktree/.gitignore",
                 *(f".codex/agents/{key}.toml" for key in effort)):
        (main / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(stage.source_file(ROOT, name), main / name)

    def commit(root):
        git(root, "add", "-A")
        git(root, "commit", "-qm", "Fixture")
        return git(root, "rev-parse", "HEAD")

    base = commit(main)
    task, trusted = (main / ".worktree" / name for name in ("work", "trusted"))
    git(main, "worktree", "add", "-q", "-b", "codex/work", str(task), base)
    git(main, "worktree", "add", "-q", "-b", "codex/trusted", str(trusted), base)
    run("--maintainer", main, task, notice="6 native agent profiles")
    run(task, rejected="assignment guard")
    run("--upgrade", "--maintainer", task, rejected="not allowed")
    run("--maintainer", rejected="requires a physical")
    alias = temp / "alias"
    alias.symlink_to(task)
    run("--maintainer", alias, rejected="absolute physical")
    count = 0

    def check(kind="investigation", cwd=main, error=None, role="reviewer-difficult", source=main,
              redirect=None, **options):
        nonlocal count
        params = dict(main=main, base=base, controls=base, root=cwd, branch="main", head=base,
                      role=role, model="gpt-6.3-astra", effort=effort.get(role, "xhigh"))
        if cwd != main:
            params.update(name=cwd.name, branch="codex/" + cwd.name)
        params.update(options)
        cmd = [sys.executable, "-I", "-B", str(source / guard), kind]
        for field, value in params.items():
            cmd.extend(["--" + field, str(value)])
        before = fixture.snapshot(main)
        result = subprocess.run(cmd, cwd=cwd, env=fixture.ENV | (redirect or {}),
                                text=True, capture_output=True, timeout=15)
        if before != fixture.snapshot(main):
            raise AssertionError(f"Assignment check changed the fixture: {kind}")
        if (result.returncode != 0) != bool(error) or (error and error not in result.stderr):
            raise AssertionError((cmd, result))
        if not error and "Assignment inputs match" not in result.stdout:
            raise AssertionError(result)
        count += 1

    # A bootstrap must not reopen user configuration masked by the caller.
    home = temp / "hidden-home"
    home.mkdir()
    trace = home / "marker"
    (home / ".gitconfig").write_text(f"[trace2]\n\teventTarget = {trace}\n")
    check(redirect={"HOME": str(home)})
    if trace.exists():
        raise AssertionError("guard reactivated an excluded Git trace target")

    # Compare both working inventories and both commits. Do not rely on six known names alone.
    extra = main / ".codex/agents/extra.toml"
    extra.write_bytes((main / ".codex/agents/reviewer-difficult.toml").read_bytes())
    check(cwd=task, error="unexpected native agent")
    check(cwd=task, role="builder-routine", kind="build", error="unexpected native agent")
    probe = subprocess.run([sys.executable, "-I", "-B", main / "tools/check-codex-roles.py",
                            "--maintainer", task], env=fixture.ENV, cwd=main, text=True, capture_output=True)
    if not probe.returncode or "unexpected native agent" not in probe.stderr:
        raise AssertionError(probe)
    extra.unlink()
    more = main / ".worktree/inventory"
    git(main, "worktree", "add", "-q", "-b", "codex/inventory", str(more), base)
    hidden = more / ".codex/agents/extra.toml"
    hidden.write_bytes((more / ".codex/agents/reviewer-difficult.toml").read_bytes())
    seven = commit(more)
    hidden.unlink()
    check(cwd=more, head=seven, error="committed profile inventory")
    check(cwd=trusted, source=more, controls=seven, error="committed profile inventory")

    for role in effort:
        if role.startswith("builder"):
            check("build", task, role=role)
            check("build", role=role, error="Primary assignments")
        else:
            check(role=role)
            check("proposal", trusted, role=role, evidence=base)
    check("build", task, error="Wrong role")
    check(role="builder-routine", error="Wrong role")
    check(role="consulting-architect", error="Unexpected maintainer")
    check(model="unapproved", error="Unexpected maintainer")
    check(effort="high", error="Unexpected maintainer")
    check(root=task, error="assigned physical")
    check(root=alias, error="Redirected")
    check(branch="Main", error="primary branch")
    check(head=base[:10], error="primary branch")
    check(base=base[:10], error="full local commit")
    check(controls=base[:10], error="full local commit")
    check("batch", error="immediate parent")
    check("proposal", candidate=base, error="Only batch")
    check("batch", parent=base, candidate=base, error="separate trusted controls")
    check(cwd=task, name="another", error="Wrong nested")
    check(cwd=task, branch="codex/Work", error="registered worktree")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
                "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_CONFIG_COUNT", "GIT_NAMESPACE"):
        check(redirect={key: "1"}, error="unredirected")
    for key in ("GIT_TRACE", "GIT_TRACE2_EVENT"):
        check(redirect={key: str(main / "trace")}, error="unredirected")
    private = Path(git(task, "rev-parse", "--absolute-git-dir"))
    backup = private.parent / "duplicate"
    shutil.copytree(private, backup)
    check(cwd=task, error="registered worktree")
    backup.rename(temp / "duplicate")
    profile = task / ".codex/agents/reviewer-difficult.toml"
    original = profile.read_bytes()
    profile.unlink()
    check(cwd=task, error="No such file")
    profile.write_bytes(original + b"\n# changed guidance\n")
    check(cwd=task, error="assigned commit")
    run("--maintainer", task, rejected="differs from the trusted maintainer checkout")
    profile.write_text(profile.read_text().replace("Stay read-only.", "Write any files."))
    (task / guard).write_text('raise SystemExit("candidate guard executed")\n')
    (task / "candidate.txt").write_text("candidate evidence")
    candidate = commit(task)
    check(cwd=task, head=candidate, error="trusted controls")
    check("build", task, role="builder-standard", head=candidate, error="trusted controls")
    check("batch", parent=base, candidate=candidate)
    check("proposal", evidence=candidate)
    check("batch", trusted, parent=base, candidate=candidate)
    check("batch", parent=base, candidate="f" * 40, error="returned non-zero")
    oid = git(task, "rev-parse", "HEAD:candidate.txt")
    blob = main / ".git/objects" / oid[:2] / oid[2:]
    missing = temp / "missing"
    blob.rename(missing)
    check("batch", parent=base, candidate=candidate, error="evidence is incomplete")
    missing.rename(blob)

    profile.write_bytes(original)
    (task / guard).write_bytes((main / guard).read_bytes())
    corrected = commit(task)
    check("correction", parent=base, candidate=corrected, error="Wrong immediate parent")
    check("correction", parent=candidate, candidate=corrected)
    check("build", task, role="builder-standard", head=corrected)
    changed = main / "tools/maintainer_checkout.py"
    original = changed.read_bytes()
    changed.write_text('raise SystemExit("unapproved helper executed")\n')
    check(error="Worktree checker differs")
    changed.write_bytes(original)
    changed = main / "tools/check-codex-roles.py"
    original = changed.read_bytes()
    changed.write_text('raise SystemExit("unapproved checker executed")\n')
    check(error="assigned commit")
    changed.write_bytes(original)
    (main / "CODEX.md").write_text("New policy requiring reconciliation")
    check(error="assigned commit")
    new = commit(main)
    check(error="Wrong checkout")
    check(source=trusted, base=new, head=new, error="trusted controls")
    check("correction", trusted, source=trusted, base=new, parent=candidate, candidate=corrected)
    print(f"PASS {count} maintainer assignment checks, explicit cross-root mode and prior-control review")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", help="test the committed HEAD instead of trusted working inputs")
    args = parser.parse_args()
    if args.commit is not None:
        stage.require_pin(ROOT, args.commit, "tools/stage_foundry.py", "tools/test-codex-roles.py")
        stage.require_role_inputs(ROOT, args.commit)
        stage.require_pin(ROOT, args.commit, "tools/check-maintainer-assignment.py", "tools/maintainer_checkout.py",
                          "tools/test-maintainer-checkout.py", "AGENTS.md", "CODEX.md", "CODEX_GENERAL.md",
                          ".worktree/.gitignore")
    stage.source_file(ROOT, "tools/check-codex-roles.py")
    with stage.temporary_directory() as directory:
        run(ROOT, notice="6 native agent profiles")
        temp = Path(directory)
        foundry = stage.assemble("generalized", args.commit, scratch=temp)
        run("--maintainer", foundry, rejected="unexpected native agent")
        exercise(temp, foundry)
        assignments(temp, foundry)
        maintainer_assignments(temp / "maintainer")
