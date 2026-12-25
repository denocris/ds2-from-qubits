"""Reproduce the Python checks from the repository root, leaving evidence in build/."""
import difflib
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build"
EXPECTED = ROOT / "verification" / "expected"
CHECKS = ("identities", "checks", "projection", "clock", "certify",
          "radial_extension", "bounded", "contours")


def run(name):
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)  # Assertions in the standalone scripts are tests.
    env.update(MPLBACKEND="Agg", MPLCONFIGDIR=str(OUT / "matplotlib"),
               PYTHONDONTWRITEBYTECODE="1")
    print(f"Running {name}.py", flush=True)
    test = subprocess.run([sys.executable, str(ROOT / "scripts" / (name + ".py"))],
                          cwd=OUT, text=True, encoding="utf-8", stdout=subprocess.PIPE,
                          env=env)
    if name != "figure":
        (OUT / (name + ".txt")).write_text(test.stdout, encoding="utf-8")
    print(test.stdout, end="", flush=True)
    test.check_returncode()
    return test.stdout


def main():
    OUT.mkdir(exist_ok=True)
    for name in CHECKS:
        actual = run(name)
        # Numerical contours have their own residual thresholds in contours.py.
        if name != "contours":
            expected = (EXPECTED / (name + ".txt")).read_text(encoding="utf-8")
            if expected != actual:
                diff = difflib.unified_diff(expected.splitlines(True), actual.splitlines(True),
                                             fromfile="reference", tofile="observed")
                raise SystemExit("".join(diff))
    pdf = OUT / "signals.pdf"
    pdf.unlink(missing_ok=True)
    run("figure")
    if not pdf.read_bytes().startswith(b"%PDF-"):
        raise SystemExit("Missing or invalid figure")
    print("Eight Python checks passed. Figure regenerated in build/signals.pdf.")


if __name__ == "__main__":
    main()
