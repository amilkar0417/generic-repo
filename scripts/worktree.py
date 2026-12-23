#!/usr/bin/env python3
"""Create or check out a branch in a same-named sibling Git worktree."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["git", *args], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    if check and result.returncode:
        detail = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(detail or f"git {' '.join(args)} failed")
    return result


def repository_root() -> Path:
    return Path(git("rev-parse", "--show-toplevel").stdout.strip()).resolve()


def validate_branch_name(name: str) -> str:
    if not name or name in {".", ".."} or "/" in name or "\\" in name:
        raise ValueError("Branch names must be a single safe directory name without slashes.")
    result = git("check-ref-format", "--branch", name, check=False)
    if result.returncode:
        raise ValueError(f"Invalid Git branch name: {name}")
    return name


def registered_worktree(branch: str) -> Path | None:
    listing = git("worktree", "list", "--porcelain").stdout
    for record in listing.strip().split("\n\n"):
        lines = record.splitlines()
        path_line = next((line for line in lines if line.startswith("worktree ")), None)
        if f"branch refs/heads/{branch}" in lines and path_line:
            return Path(path_line.removeprefix("worktree ")).resolve()
    return None


def branch_exists(branch: str) -> bool:
    return git("show-ref", "--verify", "--quiet", f"refs/heads/{branch}", check=False).returncode == 0


def worktree_path(root: Path, branch: str) -> Path:
    return root.parent / branch


def add_worktree(
    path: Path,
    branch: str,
    *,
    create_branch: bool = False,
    track: bool = False,
    start_point: str | None = None,
) -> None:
    if path.exists():
        raise RuntimeError(f"The worktree path already exists and is not registered: {path}")
    args = ["worktree", "add"]
    if track:
        args.append("--track")
    if create_branch:
        args.extend(["-b", branch])
    args.append(str(path))
    if start_point:
        args.append(start_point)
    git(*args)


def existing_path_or_none(branch: str) -> Path | None:
    path = registered_worktree(branch)
    if path is not None:
        print(f"Branch '{branch}' already has a worktree: {path}")
    return path


def create(root: Path, branch: str, start_point: str | None) -> Path:
    validate_branch_name(branch)
    existing = existing_path_or_none(branch)
    if existing:
        return existing
    if branch_exists(branch):
        raise RuntimeError(f"Branch '{branch}' exists without a registered worktree; use checkout instead.")
    path = worktree_path(root, branch)
    add_worktree(path, branch, create_branch=True, start_point=start_point)
    print(f"Created branch '{branch}' in worktree: {path}")
    return path


def checkout(root: Path, requested: str) -> Path:
    branch = validate_branch_name(requested.removeprefix("origin/"))
    remote_ref = f"origin/{branch}"

    existing = existing_path_or_none(branch)
    if existing:
        return existing

    path = worktree_path(root, branch)
    if branch_exists(branch):
        add_worktree(path, branch, start_point=branch)
    else:
        ref = f"refs/remotes/{remote_ref}"
        if git("show-ref", "--verify", "--quiet", ref, check=False).returncode:
            git("fetch", "origin", f"{branch}:{ref}")
        if git("show-ref", "--verify", "--quiet", ref, check=False).returncode:
            raise RuntimeError(f"Remote branch '{remote_ref}' was not found after fetching.")
        add_worktree(path, branch, create_branch=True, track=True, start_point=remote_ref)

    print(f"Checked out branch '{branch}' in worktree: {path}")
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create_parser = commands.add_parser("create", help="create a branch and matching worktree")
    create_parser.add_argument("branch")
    create_parser.add_argument("--start-point")
    checkout_parser = commands.add_parser("checkout", help="add an existing or origin branch to a worktree")
    checkout_parser.add_argument("branch", help="local branch name or origin/<branch>")
    args = parser.parse_args(argv)

    try:
        root = repository_root()
        if args.command == "create":
            create(root, args.branch, args.start_point)
        else:
            checkout(root, args.branch)
        return 0
    except (RuntimeError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
