"""Two regression tests from the independent review. Only temporary copies are edited."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    source = (ROOT / "lean/Cyclic.lean").read_text(encoding="utf-8")
    tests = [
        ("contradictory strong-subadditivity hypothesis", "structure SSA : Prop where",
         "\n  absurd : False"),
        ("conclusion used as a hypothesis", "theorem anchor (ssa : SSA H) (y z yz X Z : Region k)",
         "\n    (_c : d H y + d H z - d H yz ≤ lost H X + g H Z)")
    ]
    with tempfile.TemporaryDirectory(prefix="q2-test-") as directory:
        work = Path(directory)
        for folder in ("lean", "verification", "manuscript"):
            shutil.copytree(ROOT / folder, work / folder)
        for description, before, extra in tests:
            if source.count(before) != 1:
                raise SystemExit("Cannot apply test: " + description)
            (work / "lean/Cyclic.lean").write_text(source.replace(before, before + extra),
                                                    encoding="utf-8")
            check = subprocess.run([sys.executable, "-I", "-B", "verification/check_lean.py"],
                                   cwd=work, capture_output=True, text=True, timeout=300)
            if check.returncode == 0 or "Changed Cyclic statements." not in check.stderr:
                raise SystemExit(f"Regression check failed for {description}\n{check.stdout}\n{check.stderr}")
            print(f"PASS. The statement comparison rejected the {description}.")


if __name__ == "__main__":
    main()
