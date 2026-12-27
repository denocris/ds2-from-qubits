"""Run Lean's kernel on all proof modules and compare definitions, types and axioms."""
import difflib
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROOFS = ROOT / "lean"
EXPECTED = ROOT / "verification" / "expected"
MODULES = {"Cyclic": [], "Network": [], "CyclicExtra": ["Cyclic"], "NetworkExtra": ["Network"]}
VERSION = "4.24.0"
COMMIT = "797c613eb9b6d4ec95db23e3e00af9ac6657f24b"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def lean(work, *args):
    env = dict(os.environ, LEAN_PATH=str(work))
    p = subprocess.run(["lean", *args], cwd=work, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, encoding="utf-8", timeout=900, env=env)
    require(p.returncode == 0, p.stdout or f"Lean returned {p.returncode}")
    return p.stdout


def inventory(mod, text):
    """Conventions of these files. Every public declaration starts at column one."""
    imports = re.findall(r"^import +(.*)$", text, re.M)
    require(imports == MODULES[mod], f"Unexpected imports in {mod}")
    bad = re.search(r"\b(sorry|admit|sorryAx|axiom|unsafe|partial|opaque|native_decide|"
                    r"implemented_by|extern|elab|macro|run_tac|run_cmd)\b", text)
    require(not bad, f"Disallowed source token in {mod}: {bad}")
    stack, queries, names = [], [], []
    for line in text.splitlines():
        if m := re.fullmatch(r"namespace ([\w.]+)", line):
            stack.append(m[1])
        elif m := re.fullmatch(r"end ([\w.]+)", line):
            require(stack and stack.pop() == m[1], f"Namespace mismatch in {mod}")
        elif m := re.match(r"(?:noncomputable )?(theorem|def|abbrev|structure) ([\w']+)", line):
            full = ".".join([*stack, m[2]])
            if m[1] == "theorem":
                names.append(full)
                queries.append("#check @" + full)
            else:
                queries.append("#print " + full)
    require(not stack and names and names == re.findall(r"^#print axioms ([\w.']+)$", text, re.M),
            f"Missing or reordered dependency report in {mod}")
    return queries, names


def compare(name, expected, actual):
    if expected != actual:
        diff = difflib.unified_diff(expected.splitlines(), actual.splitlines(),
                                    fromfile="reviewed", tofile="current", n=2)
        raise SystemExit(f"Changed {name}. Inspect the diff before any baseline update.\n" +
                         "\n".join(diff)[:3500])


def inspect_module(work, mod):
    text = (PROOFS / (mod + ".lean")).read_text(encoding="utf-8")
    queries, names = inventory(mod, text)
    # Query the same environment as the proofs. No precompiled local object is trusted.
    tmp = work / (mod + ".lean")
    tmp.write_text(text + "\nset_option pp.fullNames true\n" + "\n".join(queries) + "\n",
                   encoding="utf-8")
    out = lean(work, "-j2", "-DwarningAsError=true", "-o", mod+".olean", tmp.name)
    lines = re.sub(r"^\S+\.lean:\d+:\d+: ", "", out, flags=re.M).splitlines(keepends=True)
    require(len(lines) > len(names), f"Missing statements in {mod}")
    for n, line in zip(names, lines):
        m = re.fullmatch(r"'([\w.']+)' (?:does not depend on any axioms|depends on axioms: \[(.*)\])",
                         line.rstrip())
        require(m and m[1] == n, f"Missing axiom report for {n} or unexpected output: {line}")
        require(not m[2] or set(m[2].split(", ")) <= ALLOWED, f"Unapproved dependency: {line}")
    return "".join(lines[:len(names)]), "".join(lines[len(names):])


def check_table():
    """Compare the encoded masks and every threshold with the printed Appendix D."""
    tex = (ROOT / "manuscript" / "appendices" / "D-contraction.tex").read_text(encoding="utf-8")
    src = (PROOFS / "Network.lean").read_text(encoding="utf-8")
    table = tex.split("Orienting cuts away")[1]
    words = table.split("% BEGIN-DATA")[1].split("% END-DATA")[0]
    digits = words.split(r"\begin{verbatim}")[1].split(r"\end{verbatim}")[0].split()

    def row(key):
        return re.search(" " + key + r"&=\(([^)]+)\)", table)[1].split(",")

    def mask(region):
        require(len(set(region)) == len(region), "Repeated terminal in region")
        return sum(1 << "ABCDEFGO".index(c) for c in region)

    regions = list(map(mask, row("L")))
    targets = list(map(mask, row("R")))
    a, b = list(map(int, row("a"))), list(map(int, row("b")))
    require(len(regions) == len(a) == 7 and len(targets) == len(b) == 11 and
            min(a + b) > 0 and len(digits) == 128, "Unexpected certificate dimensions")
    require(all(re.fullmatch("[0-9]{11}", x) and all(int(v) <= limit for v, limit in zip(x, b))
                for x in digits), "Bad certificate digit")
    left = [(m, j) for j, m in enumerate(regions) for _ in range(a[j])]
    right = [(m, sum((int(word[j]) >= h) << u for u, word in enumerate(digits)))
             for j, m in enumerate(targets) for h in range(1, b[j] + 1)]
    data = src.split("def left : List Tag :=")[1].split("def label ")[0]
    rows = data.split("def right : List Tag :=")
    require(len(rows) == 2, "Bad Lean cut table")
    for row_text, pairs in zip(rows, (left, right)):
        nums = re.findall(r"\((\d+), (0x[\da-f]+|\d+)\)", row_text)
        require([(int(i), int(j, 0)) for i, j in nums] == pairs,
                "Lean cut table differs from Appendix D")
    require("pack " + " ".join(f"(p {m} x)" for m in regions) in src and
            "pack " + " ".join(f"(bit {m} t)" for m in regions) in src,
            "Vertex encoding differs from Appendix D")
    print(f"Appendix D matches {len(digits)} words, {len(left)} left and {len(right)} right tags.")
    # Compare the actual Lean edge list, including multiplicity, to Table 2.
    from collections import Counter
    graph = (ROOT / "manuscript" / "sections" / "04-removal.tex").read_text(encoding="utf-8")
    keys = "ABCDEFGOabcdefghijk"
    inside = re.search(r"% G-EDGES (.*)", graph)[1].split()
    row_text = graph.split("Terminal neighbours &")[1].split(r"\\")[0]
    neighbors = re.findall(r"\$([A-O]+)\$", row_text)
    require(len(neighbors) == 11 and len(inside) == 12, "Unexpected Table 2 shape")
    edges = [(keys.index(u), keys.index(v)) for u, v in inside]
    edges.extend((8 + j, keys.index(c)) for j, tags in enumerate(neighbors) for c in tags)
    lean = (PROOFS / "NetworkExtra.lean").read_text(encoding="utf-8")
    row_text = lean.split("theorem G_explicit : G = ")[1].split(" := by")[0]
    encoded = [(int(u), int(v)) for u, v in re.findall(r"\((\d+),(\d+)\)", row_text)]
    require(len(edges) == 36 and Counter(tuple(sorted(e)) for e in edges) ==
            Counter(tuple(sorted(e)) for e in encoded), "Lean edge list differs from Table 2")
    print("Table 2 matches all 36 edges with multiplicities.")


def main():
    require(shutil.which("lean"), "Lean 4.24.0 required. See lean/README.md.")
    require((PROOFS / "lean-toolchain").read_text().strip() == f"leanprover/lean4:v{VERSION}",
            "Unexpected Lean pin")
    require({p.relative_to(PROOFS).as_posix() for p in PROOFS.rglob("*.lean")} ==
            {m+".lean" for m in MODULES}, "Unexpected or missing Lean module")
    check_table()
    with tempfile.TemporaryDirectory(prefix="q2-lean-") as directory:
        work = Path(directory)
        shutil.copyfile(PROOFS / "lean-toolchain", work / "lean-toolchain")
        version = lean(work, "--version").strip()
        require(f"version {VERSION}," in version and COMMIT in version, f"Unexpected toolchain {version}")
        print(version)
        records = []
        for mod in MODULES:
            print("Checking", mod, flush=True)
            axioms, statements = inspect_module(work, mod)
            compare(mod + " statements", (EXPECTED / "statements" / (mod+".txt")).read_text(
                encoding="utf-8"), statements)
            records.extend(axioms.splitlines())
        compare("axiom reports", (EXPECTED / "lean.txt").read_text(encoding="utf-8"),
                "\n".join(records) + "\n")
        print(f"PASS. {len(records)} named theorems. All reviewed definitions, statements and axiom reports match.")


if __name__ == "__main__":
    main()
