"""Built-in harness map, so install.py works on a machine without agent-hooks.

Source: https://github.com/benpham3206/agent-hooks/blob/a9e6c61a68526612a2fc39195b96a7e2f5628005/skills/propagate-across-harnesses/fanout.py
Upstream file SHA-256: 47651f55cfafaa9c66b897acebabcc82f35e421a752f86099236ac8f4d8d38d7
Originally extracted: SKILL_DIRS, points_to, link_skill.
Local adaptations: reduced module imports and HOME initialization. Left out: the
skill scan, which runs agent-hooks' skill_guard.py. This repo's skills are reviewed through
pull requests, the same exemption fanout.py gives agent-hooks' own skills.
Refresh upstream definitions only from a reviewed commit; preserve these local adaptations.
"""
from __future__ import annotations

import os
from pathlib import Path

HOME = Path.home()
SKILLS = HOME / ".agents/skills"
WINDOWS = os.name == "nt"
DEVIN_SKILLS = Path(os.environ["APPDATA"], "devin/skills") if WINDOWS else HOME / ".config/devin/skills"

# Harness skill directories.
SKILL_DIRS = [HOME / p for p in (
    ".claude/skills", ".codex/skills", ".grok/skills", ".kimi/skills", ".gemini/skills",
    ".copilot/skills", ".cursor/skills", ".kiro/skills", ".qoder/skills", ".omp/agent/skills",
    ".t3/skills", ".warp/skills", ".codeium/windsurf/skills",
    ".hermes/skills", ".openclaw/skills", ".pi/agent/skills",
)] + [DEVIN_SKILLS]


def points_to(dest: Path, src: Path) -> bool:
    """dest is a link to src. Falls back to reading the link when it cannot be followed:
    Windows OpenSSH sessions refuse to traverse junctions made without admin rights
    (WinError 448, "untrusted mount point"), and this tool's links point straight at src."""
    try:
        return dest.resolve() == src.resolve()
    except OSError:
        try:
            target = os.readlink(dest)
        except OSError:
            return False
        for prefix in ("\\\\?\\", "\\??\\"):
            target = target.removeprefix(prefix)
        return os.path.normcase(os.path.normpath(target)) == os.path.normcase(os.path.normpath(src))


def link_skill(name: str, dirs: list[Path], check: bool, source_root: Path = SKILLS) -> int:
    src = source_root / name
    if not (src / "SKILL.md").is_file():
        raise SystemExit(f"fanout: {src}/SKILL.md is missing; write the canonical skill first")
    drift = 0
    for d in dirs:
        dest = d / name
        if not d.is_dir():
            print(f"skip     absent: {d}")
        elif points_to(dest, src):
            print(f"ok       {dest}")
        elif os.path.lexists(dest):
            drift += 1
            print(f"CONFLICT {dest} is not a link to {src}; left as is")
        elif check:
            drift += 1
            print(f"MISSING  {dest}")
        elif WINDOWS:
            import _winapi  # a junction needs no admin or Developer Mode, unlike a symlink

            _winapi.CreateJunction(str(src), str(dest))
            print(f"linked   {dest} (junction)")
        else:
            dest.symlink_to(src)
            print(f"linked   {dest}")
    return drift
