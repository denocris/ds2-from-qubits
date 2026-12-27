"""Build the two Q2 release archives from an explicit list of project inputs."""
import argparse
import hashlib
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
MS = ROOT / "manuscript"
BUILD = ROOT / "build"
PREFIX = "Q2-bell-extraction/"


def audit():
    log = (MS / "main.log").read_text(errors="replace")
    bib = (MS / "main.blg").read_text(errors="replace")
    errors = re.findall(r"^.*(?:undefined (?:references|citations)|multiply defined|"
                        r"(?:citation|reference) .*undefined|overfull .[hv]box|"
                        r"rerun to get|duplicate destination|warning--).*$",
                        log + "\n" + bib, flags=re.I | re.M)
    if errors:
        raise SystemExit("\n".join(errors))
    aux = (MS / "main.aux").read_text()
    keys = re.findall(r"^@\w+\{([^,]+),", (MS / "refs.bib").read_text(), re.M)
    cited = {k for group in re.findall(r"\\citation\{(.*?)\}", aux) for k in group.split(",")}
    entries = re.findall(r"\\bibcite\{(.*?)\}", aux)
    if not keys or sorted(cited) != sorted(keys) or sorted(entries) != sorted(keys):
        raise SystemExit("Uncited, duplicate or unbuilt bibliography items")
    print(f"Final LaTeX pass checked, {len(entries)} references.")


def inputs():
    for pattern in ("*.tex", "sections/*.tex", "appendices/*.tex", "figures/*.tex",
                    "q2.bst", "refs.bib"):
        yield from MS.glob(pattern)


def files(kind):
    if kind == "source":
        return {p.relative_to(MS).as_posix(): p for p in [*inputs(), MS / "main.bbl"]}
    paths = list(inputs())
    for name in ("README.md", "CITATION.cff", "LICENSE", "Makefile", ".gitignore",
                 ".python-version", "paper.pdf", "verify.sh"):
        paths.append(ROOT / name)
    for pattern in ("scripts/*.py", "scripts/*.cpp", "scripts/requirements.txt",
                    "scripts/crosschecks/*.py", "scripts/crosschecks/*.cpp",
                    "verification/*.md", "verification/*.py", "verification/data/*.json",
                    "verification/expected/**/*.txt", "lean/README.md", "lean/lean-toolchain",
                    "lean/*.lean"):
        paths.extend(ROOT.glob(pattern))
    return {PREFIX + p.relative_to(ROOT).as_posix(): p for p in paths}


def pack(kind):
    BUILD.mkdir(exist_ok=True)
    tag = "LaTeX" if kind == "source" else "GitHub"
    target = BUILD / f"Q2-Bell-Extraction-{tag}.zip"
    entries = {name: p.read_bytes() for name, p in files(kind).items()}
    if kind == "project":
        entries[PREFIX + "SHA256SUMS"] = "".join(
            hashlib.sha256(data).hexdigest() + "  " + name[len(PREFIX):] + "\n"
            for name, data in sorted(entries.items())).encode()
    with ZipFile(target, "w") as archive:
        for name, data in sorted(entries.items()):
            info = ZipInfo(name, (2026, 12, 26, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (0o100755 if name.endswith(".sh") else 0o100644) << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(target) as archive:
        if archive.testzip() is not None:
            raise SystemExit("Archive integrity error")
    print(target.name, len(entries), "files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=("audit", "project", "source"))
    task = parser.parse_args().task
    audit()
    if task != "audit":
        pack(task)
