#!/usr/bin/env python3
"""CI guard: a pull request that changes installed skill content must bump
`metadata.version` in .claude-plugin/marketplace.json.

Installed copies are pinned to a version; without a bump they keep serving the
old content (CONTRIBUTING / CLAUDE.md rule, previously enforced only by prose).

Usage: check_version_bump.py [BASE_REF]   (default: origin/main)
Compares HEAD against the merge-base with BASE_REF. Exit 1 when installed
content changed and the version did not increase.

"Installed content" is any file under skills/ except:
  - examples/ (committed eval evidence, never served to users);
  - test_*.py (tests are not behaviour a user's copy runs).
Everything else counts, including assets/, references/, agents/ and scripts/.
"""
import json
import re
import subprocess
import sys

MARKETPLACE = ".claude-plugin/marketplace.json"
SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")


def is_installed_content(path: str) -> bool:
    if not path.startswith("skills/"):
        return False
    parts = path.split("/")
    if "examples" in parts[:-1]:
        return False
    if parts[-1].startswith("test_") and parts[-1].endswith(".py"):
        return False
    return True


def parse_version(v):
    m = SEMVER.match(v or "")
    return tuple(int(x) for x in m.groups()) if m else None


def evaluate(changed, base_version, head_version):
    """Return (ok, message). Pure function so it can be tested without git."""
    touched = sorted(p for p in changed if is_installed_content(p))
    if not touched:
        return True, "OK: no installed skill content changed, no version bump needed"
    base, head = parse_version(base_version), parse_version(head_version)
    if head is None:
        return False, f"metadata.version {head_version!r} is not X.Y.Z"
    if base is None:
        return True, f"OK: base version {base_version!r} unparseable; cannot compare"
    shown = ", ".join(touched[:5]) + (f" (+{len(touched) - 5} more)" if len(touched) > 5 else "")
    if head > base:
        return True, f"OK: installed content changed ({shown}) and version bumped {base_version} -> {head_version}"
    return False, (
        f"installed skill content changed ({shown}) but metadata.version is "
        f"{head_version} (base {base_version}). Bump it in {MARKETPLACE}; "
        "installed copies keep serving the old version without a bump."
    )


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def version_at(rev):
    try:
        return json.loads(git("show", f"{rev}:{MARKETPLACE}"))["metadata"]["version"]
    except (subprocess.CalledProcessError, KeyError, json.JSONDecodeError):
        return None


def main() -> int:
    base_ref = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
    try:
        base = git("merge-base", base_ref, "HEAD").strip()
    except subprocess.CalledProcessError as e:
        # Fail loudly: a skipped check must not look like a pass.
        print(f"::error::cannot find merge-base with {base_ref}; version-bump check NOT run ({e.stderr.strip()})")
        return 1
    changed = git("diff", "--name-only", base, "HEAD").splitlines()
    ok, msg = evaluate(changed, version_at(base), version_at("HEAD"))
    print(msg if ok else f"::error::{msg}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
