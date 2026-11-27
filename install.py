#!/usr/bin/env python3
"""Install, update or remove the War Room kit for Claude Code.

Usage:
  python3 install.py                     install for every project (~/.claude)
  python3 install.py --project PATH      install into one repo (PATH/.claude), committable
  python3 install.py --enable-teams      also turn on Claude Code agent teams (experimental)
  python3 install.py --dry-run           show what would change and write nothing
  python3 install.py --uninstall         remove exactly what this kit installed

Safe by design: existing files that differ are backed up before being replaced,
CLAUDE.md is edited only between War Room markers, settings.json is merged rather
than overwritten (and left alone if it isn't valid JSON), and uninstall removes only
the files recorded in the kit's manifest.
"""
from __future__ import annotations

import argparse
import filecmp
import json
import os
import shutil
import sys
import time
from pathlib import Path

KIT_VERSION = "1.0.0"
KIT_ROOT = Path(__file__).resolve().parent / "claude"
MANIFEST_NAME = ".war-room-kit.json"
MARK_START = "<!-- war-room-kit:start -->"
MARK_END = "<!-- war-room-kit:end -->"
TEAMS_FLAG = "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS"
PAYLOAD_DIRS = ("agents", "skills")


class Installer:
    def __init__(self, claude_dir: Path, claude_md: Path, dry_run: bool) -> None:
        self.claude_dir = claude_dir
        self.claude_md = claude_md
        self.dry_run = dry_run
        self.stamp = time.strftime("%Y%m%d-%H%M%S")
        self.manifest_path = claude_dir / MANIFEST_NAME

    # ---------- helpers ----------
    def log(self, action: str, path: Path) -> None:
        prefix = "[dry-run] " if self.dry_run else ""
        print(f"{prefix}{action:<9} {path}")

    def backup(self, path: Path) -> None:
        dest = path.with_name(f"{path.name}.bak-{self.stamp}")
        self.log("backup", dest)
        if not self.dry_run:
            shutil.copy2(path, dest)

    def load_manifest(self) -> dict:
        if self.manifest_path.is_file():
            try:
                return json.loads(self.manifest_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                sys.exit(f"Manifest {self.manifest_path} is corrupt; fix or delete it and re-run.")
        return {}

    def save_manifest(self, data: dict) -> None:
        if not self.dry_run:
            self.claude_dir.mkdir(parents=True, exist_ok=True)
            self.manifest_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

    # ---------- payload ----------
    def payload_files(self) -> list[Path]:
        files: list[Path] = []
        for sub in PAYLOAD_DIRS:
            files.extend(p for p in sorted((KIT_ROOT / sub).rglob("*")) if p.is_file())
        return files

    def install_files(self) -> list[str]:
        installed: list[str] = []
        for src in self.payload_files():
            rel = src.relative_to(KIT_ROOT)
            dest = self.claude_dir / rel
            if dest.exists():
                if filecmp.cmp(src, dest, shallow=False):
                    self.log("same", dest)
                    installed.append(rel.as_posix())
                    continue
                self.backup(dest)
                self.log("update", dest)
            else:
                self.log("create", dest)
            if not self.dry_run:
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dest)
            installed.append(rel.as_posix())
        return installed

    # ---------- CLAUDE.md ----------
    def snippet_block(self) -> str:
        body = (KIT_ROOT / "CLAUDE.snippet.md").read_text(encoding="utf-8").strip()
        return f"{MARK_START}\n{body}\n{MARK_END}"

    @staticmethod
    def strip_block(text: str) -> tuple[str, bool]:
        start, end = text.find(MARK_START), text.find(MARK_END)
        if start == -1 or end == -1 or end < start:
            return text, False
        end += len(MARK_END)
        before, after = text[:start].rstrip("\n"), text[end:].lstrip("\n")
        joined = before + ("\n\n" if before and after else "") + after
        return (joined + "\n") if joined else "", True

    def write_claude_md(self) -> None:
        existing = self.claude_md.read_text(encoding="utf-8") if self.claude_md.is_file() else ""
        base, had_block = self.strip_block(existing)
        new = (base.rstrip("\n") + "\n\n" if base.strip() else "") + self.snippet_block() + "\n"
        if new == existing:
            self.log("same", self.claude_md)
            return
        if existing and not had_block:
            self.backup(self.claude_md)
        self.log("update" if existing else "create", self.claude_md)
        if not self.dry_run:
            self.claude_md.parent.mkdir(parents=True, exist_ok=True)
            self.claude_md.write_text(new, encoding="utf-8")

    def remove_claude_md_block(self) -> None:
        if not self.claude_md.is_file():
            return
        text = self.claude_md.read_text(encoding="utf-8")
        new, had_block = self.strip_block(text)
        if not had_block:
            return
        self.log("edit", self.claude_md)
        if not self.dry_run:
            if new.strip():
                self.claude_md.write_text(new, encoding="utf-8")
            else:
                self.claude_md.unlink()

    # ---------- settings.json ----------
    def settings_path(self) -> Path:
        return self.claude_dir / "settings.json"

    def read_settings(self) -> dict | None:
        path = self.settings_path()
        if not path.is_file():
            return {}
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(f"warning   {path} is not valid JSON; left untouched. Add the flag by hand.")
            return None
        if not isinstance(data, dict):
            print(f"warning   {path} is not a JSON object; left untouched.")
            return None
        return data

    def set_teams_flag(self, enable: bool) -> bool:
        """Set or clear the flag. Returns True if this call changed the file."""
        data = self.read_settings()
        if data is None:
            return False
        env = data.get("env") if isinstance(data.get("env"), dict) else {}
        if enable:
            if env.get(TEAMS_FLAG) == "1":
                self.log("same", self.settings_path())
                return False
            env[TEAMS_FLAG] = "1"
        else:
            if TEAMS_FLAG not in env:
                return False
            env.pop(TEAMS_FLAG)
        if env:
            data["env"] = env
        else:
            data.pop("env", None)
        path = self.settings_path()
        if path.is_file():
            self.backup(path)
        self.log("update" if path.is_file() else "create", path)
        if not self.dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        return True

    # ---------- top level ----------
    def install(self, enable_teams: bool) -> None:
        manifest = self.load_manifest()
        files = self.install_files()
        # Files from an older kit version that no longer ship get removed.
        for stale in sorted(set(manifest.get("files", [])) - set(files)):
            self.remove_file(self.claude_dir / stale)
        self.write_claude_md()
        teams_by_kit = bool(manifest.get("teams_enabled_by_kit"))
        if enable_teams:
            teams_by_kit = self.set_teams_flag(True) or teams_by_kit
        self.save_manifest({
            "version": KIT_VERSION,
            "files": files,
            "claude_md": str(self.claude_md),
            "teams_enabled_by_kit": teams_by_kit,
        })
        print(f"\nWar Room kit {KIT_VERSION} installed in {self.claude_dir}")
        print("Restart Claude Code (or start a new session), then run:  /war-room <your brief>")

    def remove_file(self, path: Path) -> None:
        if path.is_file():
            self.log("remove", path)
            if not self.dry_run:
                path.unlink()
                self.prune_empty_dirs(path.parent)

    def prune_empty_dirs(self, start: Path) -> None:
        stop = {self.claude_dir / d for d in PAYLOAD_DIRS} | {self.claude_dir}
        cur = start
        while cur not in stop and cur.is_dir() and not any(cur.iterdir()):
            cur.rmdir()
            cur = cur.parent

    def uninstall(self) -> None:
        manifest = self.load_manifest()
        if not manifest:
            sys.exit(f"No War Room manifest in {self.claude_dir}; nothing to uninstall.")
        for rel in manifest.get("files", []):
            self.remove_file(self.claude_dir / rel)
        self.remove_claude_md_block()
        if manifest.get("teams_enabled_by_kit"):
            self.set_teams_flag(False)
        self.log("remove", self.manifest_path)
        if not self.dry_run:
            self.manifest_path.unlink(missing_ok=True)
            # Remove top-level folders only if the kit left them empty.
            for d in [self.claude_dir / sub for sub in PAYLOAD_DIRS] + [self.claude_dir]:
                if d.is_dir() and not any(d.iterdir()):
                    d.rmdir()
        print("\nWar Room kit removed. Backups (*.bak-*) were kept.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", type=Path, help="install into PATH/.claude instead of the user config")
    parser.add_argument("--enable-teams", action="store_true", help=f"set {TEAMS_FLAG}=1 in settings.json")
    parser.add_argument("--uninstall", action="store_true", help="remove what this kit installed")
    parser.add_argument("--dry-run", action="store_true", help="print actions without writing")
    args = parser.parse_args()

    if not (KIT_ROOT / "agents").is_dir():
        sys.exit(f"Kit payload not found at {KIT_ROOT}. Run this script from the unzipped kit folder.")

    if args.project:
        root = args.project.expanduser().resolve()
        if not root.is_dir():
            sys.exit(f"Project folder {root} does not exist.")
        claude_dir, claude_md = root / ".claude", root / "CLAUDE.md"
    else:
        config = os.environ.get("CLAUDE_CONFIG_DIR")
        claude_dir = Path(config).expanduser() if config else Path.home() / ".claude"
        claude_md = claude_dir / "CLAUDE.md"

    installer = Installer(claude_dir, claude_md, args.dry_run)
    if args.uninstall:
        installer.uninstall()
    else:
        installer.install(args.enable_teams)


if __name__ == "__main__":
    main()
