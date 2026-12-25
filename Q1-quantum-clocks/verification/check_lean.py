"""Check the supplied theorem bodies with Lean and print all their axiom dependencies."""
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / "lean"
OUT = ROOT / "build"


def main():
    if not shutil.which("lean"):
        raise SystemExit("Lean is missing. Install the pinned toolchain as in lean/README.md.")
    version = subprocess.check_output(["lean", "--version"], cwd=LEAN, text=True)
    print(version, end="", flush=True)
    pin = (LEAN / "lean-toolchain").read_text().strip().split(":v")[-1]
    if not re.search(r"\bversion " + re.escape(pin) + r"\b", version):
        raise SystemExit("Expected Lean " + pin)
    source = (LEAN / "Clocks.lean").read_text(encoding="utf-8")
    names = re.findall(r"^theorem\s+(\w+)\b", source, re.MULTILINE)
    if len(set(names)) != 14:
        raise SystemExit("Update the inventory if the set of Lean statements changes.")
    if set(names) != set(re.findall(r"^#print axioms (\w+)$", source, re.MULTILINE)):
        raise SystemExit("Every theorem must have an axiom report.")
    OUT.mkdir(exist_ok=True)
    result = subprocess.run(["lean", "Clocks.lean"], cwd=LEAN, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (OUT / "lean.txt").write_text(version + result.stdout, encoding="utf-8")
    print(result.stdout, end="")
    result.check_returncode()
    if "sorryAx" in result.stdout or "declaration uses 'sorry'" in result.stdout:
        raise SystemExit("A proof depends on sorry.")
    print("Lean checked the 14 statements. See build/lean.txt for axiom reports.")


if __name__ == "__main__":
    main()
