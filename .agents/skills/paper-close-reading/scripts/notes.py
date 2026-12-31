"""Local concept and field notes for Read Paper. Python 3.9+, standard library."""
import argparse
from datetime import date
from hashlib import sha256
import json
import os
from pathlib import Path
import stat
import sys

CONFIG = Path.home() / ".config" / "read-paper" / "notes-root.txt"
PENDING_NAME = ".read-paper-pending"
VERSION = "read-paper-v1\n"


def check_path(path):
    """Keep this store independent of symlinks and Windows junctions."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
        raise ValueError(f"Linked path refused: {path.name}")


def notes_root():
    check_path(CONFIG)
    try:
        lines = CONFIG.read_text(encoding="utf-8-sig").splitlines()
    except FileNotFoundError:
        return Path.home() / "Reading Knowledge"
    if len(lines) != 1 or not Path(lines[0]).is_absolute():
        raise ValueError("Set one absolute folder path in notes-root.txt.")
    return Path(lines[0])


def open_store(root, initialize):
    marker = root / ".read-paper-local"
    check_path(root)
    check_path(marker)
    if initialize:
        root.mkdir(mode=0o700, exist_ok=True)
    if os.path.lexists(root / PENDING_NAME):
        raise ValueError("Unfinished note transaction. Inspect .read-paper-pending before continuing.")
    if any((root / name).exists() for name in (".git", "AGENTS.md")) or (root.parent / ".git").exists():
        raise ValueError("This folder has its own management rules. Use its authorized workflow.")
    if initialize and not marker.exists():
        if any(root.iterdir()):
            raise ValueError("Use an empty folder for local notes. Existing notes were left untouched.")
        with marker.open("x", encoding="utf-8", newline="\n") as out:
            out.write(VERSION)
    if not marker.exists():
        return False
    if not marker.is_file() or marker.read_text(encoding="utf-8") != VERSION:
        raise ValueError("Unrecognized local note marker. Check the selected folder.")
    return True


def note_path(root, title):
    if (not title or title != title.strip() or title[0] == "." or title.endswith(".")
            or any(ord(c) < 32 or c in '<>:"/\\|?*' for c in title)):
        raise ValueError("Supply a single concept title without a path or special filename characters.")
    path = root / (title + ".md")
    if path.is_reserved():
        raise ValueError("Reserved filename. Pick another concept title.")
    check_path(path)
    return path


def revision(data):
    return sha256(data).hexdigest()


def save(args, path):
    pending = path.parent / PENDING_NAME
    body = sys.stdin.buffer.read().decode("utf-8-sig").strip()
    if not body:
        raise ValueError("Supply the Markdown entry on stdin.")
    # Exclusive staging also serializes writers. A crashed writer leaves its draft for review.
    with pending.open("xb") as draft:
        try:
            if args.action == "new":
                if path.exists():
                    raise ValueError("Concept exists. Read it before adding an entry.")
                aliases = json.dumps(args.alias, ensure_ascii=False)
                old = f"---\naliases: {aliases}\n---\n\n# {args.title}\n".encode("utf-8")
            else:
                old = path.read_bytes()
                if revision(old) != args.revision:
                    raise ValueError("Note changed. Read the current revision and reconcile it first.")
            entry = f"\n\n## {date.today().isoformat()}\n\n{body}\n".encode("utf-8")
            draft.write(old + entry)
            draft.flush()
            os.fsync(draft.fileno())
        except Exception:
            draft.close()
            pending.unlink()
            raise
    check_path(path)
    if args.action == "new":
        # Exclusive creation keeps an external editor's new file intact.
        os.link(pending, path)
        pending.unlink()
    else:
        if path.read_bytes() != old:
            raise ValueError("Concurrent change. Reconcile the draft in .read-paper-pending.")
        os.replace(pending, path)
    if path.read_bytes() != old + entry:
        raise ValueError("Could not verify the saved note. Check it before trying again.")
    print(path)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("init")
    commands.add_parser("status", help="Check the configured folder without reading note contents")
    find = commands.add_parser("find")
    find.add_argument("--fields", action="store_true", help="Search only Field - <name> notes")
    find.add_argument("terms", nargs="+")
    for command in ("read", "new", "append"):
        sub = commands.add_parser(command)
        sub.add_argument("title")
        if command == "new":
            sub.add_argument("--alias", action="append", default=[])
        if command == "append":
            sub.add_argument("revision")
    args = parser.parse_args()
    root = notes_root()
    enabled = open_store(root, args.action == "init")
    if args.action == "status":
        print("enabled" if enabled else "off")
        return
    if not enabled:
        raise ValueError("Local notes are off. Run init only at the reader's request.")
    if args.action == "init":
        print(root)
    elif args.action == "find":
        terms = [s.strip().casefold() for s in args.terms]
        if not all(terms):
            raise ValueError("Supply a concept, synonym or mechanism.")
        matches = []
        for path in sorted(root.glob("*.md")):
            if path.name.startswith(".") or (args.fields and not path.stem.casefold().startswith("field - ")):
                continue
            check_path(path)
            text = path.stem + "\n" + path.read_text(encoding="utf-8-sig")
            if any(t in text.casefold() for t in terms):
                matches.append(path.stem)
        print(json.dumps(matches, ensure_ascii=False))
    elif args.action == "read":
        data = note_path(root, args.title).read_bytes()
        print("Revision", revision(data))
        print(data.decode("utf-8-sig"))
    else:
        save(args, note_path(root, args.title))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(f"Local notes: {error}")
