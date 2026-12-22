"""Check recorded file inventories and build per-project release archives.

Inventories live in tools/inventory/ in `shasum -a 256` format:

* programme-README.sha256 lists files relative to the repository root.
* <project-dir>.sha256 lists every file of one research project relative to
  that project's directory, e.g. Q1-quantum-clocks.sha256.

Subcommands
  check                     verify every inventory against the working tree
  archive <project-dir>     verify one project, then write a deterministic ZIP
                            containing exactly its inventoried files to dist/

An inventory records the approved state of a project. When a revision is
intended, review the change and regenerate the inventory deliberately:
  (cd Q1-quantum-clocks && find . -type f ! -name .DS_Store | sed 's#^./##' \
     | LC_ALL=C sort | xargs shasum -a 256) > tools/inventory/Q1-quantum-clocks.sha256
"""
import argparse
import hashlib
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "tools" / "inventory"
DIST = ROOT / "dist"
# Fixed timestamp so that identical inputs give byte-identical archives.
EPOCH = (1980, 1, 1, 0, 0, 0)
# Never archived even if present on disk beside the inventoried files.
GENERATED = {".venv", "__pycache__", "build", ".DS_Store", ".lake"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_inventory(name):
    path = INVENTORY / name
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, rel = line.split(None, 1)
            entries.append((digest, rel.lstrip("*")))
    base = ROOT if name == "programme-README.sha256" else ROOT / path.stem
    return base, entries


def verify(name):
    base, entries = read_inventory(name)
    problems = []
    for digest, rel in entries:
        target = base / rel
        if not target.is_file():
            problems.append("missing   " + str(target.relative_to(ROOT)))
        elif sha256(target) != digest:
            problems.append("modified  " + str(target.relative_to(ROOT)))
    return base, entries, problems


def untracked_extras(base, entries):
    """Files on disk in the project that the inventory does not list."""
    listed = {rel for _, rel in entries}
    extras = []
    for p in sorted(base.rglob("*")):
        rel = p.relative_to(base)
        if p.is_file() and not GENERATED.intersection(rel.parts) and rel.as_posix() not in listed:
            extras.append(rel.as_posix())
    return extras


def cmd_check(_):
    failed = False
    for inv in sorted(INVENTORY.glob("*.sha256")):
        base, entries, problems = verify(inv.name)
        status = "FAIL" if problems else "OK"
        print(f"{status:4}  {inv.name}: {len(entries) - len(problems)}/{len(entries)} files match")
        for p in problems:
            print("      " + p)
        failed |= bool(problems)
    if failed:
        raise SystemExit("Integrity check failed. Do not regenerate an inventory without reviewing the change.")


def git(*args):
    r = subprocess.run(["git", *args], cwd=ROOT, text=True, capture_output=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def default_label(prefix):
    tag = git("describe", "--tags", "--exact-match", "--match", prefix + "-v*", "HEAD")
    if tag:
        return tag[len(prefix) + 1:]
    commit = git("rev-parse", "--short=12", "HEAD")
    dirty = git("status", "--porcelain", "--", ".")
    if commit:
        return commit + ("-dirty" if dirty else "")
    return "uncommitted"


def cmd_archive(args):
    project = args.project.rstrip("/")
    name = project + ".sha256"
    if not (INVENTORY / name).is_file():
        raise SystemExit(f"No inventory tools/inventory/{name}")
    base, entries, problems = verify(name)
    if problems:
        print("\n".join(problems))
        raise SystemExit("Refusing to archive: files differ from the inventory.")
    extras = untracked_extras(base, entries)
    if extras:
        print("Not in the inventory, therefore not archived:")
        print("\n".join("  " + e for e in extras))
    prefix = project.split("-", 1)[0]
    label = args.label or default_label(prefix)
    DIST.mkdir(exist_ok=True)
    out = DIST / f"{project}-{label}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for _, rel in sorted(entries, key=lambda e: e[1]):
            src = base / rel
            info = zipfile.ZipInfo(f"{project}/{rel}", date_time=EPOCH)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (src.stat().st_mode & 0o777 | 0o100000) << 16
            z.writestr(info, src.read_bytes())
    digest = sha256(out)
    (out.parent / (out.name + ".sha256")).write_text(f"{digest}  {out.name}\n", encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT)} ({len(entries)} files)\nsha256 {digest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check").set_defaults(func=cmd_check)
    a = sub.add_parser("archive")
    a.add_argument("project", help="project directory, e.g. Q1-quantum-clocks")
    a.add_argument("--label", help="version label; default: matching tag, else commit")
    a.set_defaults(func=cmd_archive)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    sys.exit(main())
