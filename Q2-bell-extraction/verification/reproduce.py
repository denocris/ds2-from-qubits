"""Verify the frozen supplement against the current modular manuscript."""
from pathlib import Path
import argparse
import difflib
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
EXPECTED = ROOT / "verification" / "expected"
DATA = ROOT / "verification" / "data"
MAIN = ("tests", "layers", "vertices", "separation", "network", "extensions", "physical")
CROSS = ("gf4096", "controls", "matched", "splits", "g8", "enc", "neg", "dist", "misc")
FLOAT = re.compile(r'(?<![\w.])([-+]?(?:\d+\.\d+(?:[Ee][+-]?\d+)?|\d+[Ee][+-]?\d+))(?![\w.])')


def manuscript():
    """Follow actual input order, including both TikZ files. No generated TeX required."""
    base = ROOT / "manuscript"
    def expand(name):
        path = (base / (name + ".tex")).resolve()
        if not path.is_relative_to(base):
            raise ValueError(name)
        return re.sub(r'\\input\{([^}]+)\}', lambda m: expand(m[1]).rstrip(),
                      path.read_text(encoding="utf-8"))
    return expand("main")


def compare(name, output, tol=0):
    expected = (EXPECTED / name).read_text(encoding="utf-8")
    if expected == output:
        return
    if tol:
        left, right = FLOAT.split(expected), FLOAT.split(output)
        if left[::2] == right[::2] and all(
            math.isfinite(float(b)) and abs(float(a) - float(b)) <= tol
            for a, b in zip(left[1::2], right[1::2], strict=True)
        ):
            return
    delta = difflib.unified_diff(expected.splitlines(), output.splitlines(),
                                 fromfile=name, tofile="observed", lineterm="")
    raise SystemExit("\n".join(delta) + "\nVerification failed")


def verify(full):
    env = os.environ.copy()
    workers = env.get("OMP_NUM_THREADS", "4")
    env.update(OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1",
               PYTHONHASHSEED="0", PYTHONUTF8="1", PYTHONNOUSERSITE="1")
    env.pop("PYTHONPATH", None)
    env.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory(prefix="q2-") as work:
        tmp = Path(work)

        def run(*cmd, cwd=tmp, threads="1"):
            print("+", *[Path(x).name for x in cmd], flush=True)
            result = subprocess.run(cmd, check=True, cwd=cwd,
                                    env=dict(env, OMP_NUM_THREADS=threads),
                                    stdout=subprocess.PIPE, text=True, encoding="utf-8")
            print(result.stdout, end="", flush=True)
            return result.stdout

        # Preserve the input layout of the two independently written implementations.
        tex = manuscript()
        for f in [*SCRIPTS.glob("*.py"), *DATA.glob("*.json")]:
            shutil.copyfile(f, tmp / f.name)
        (tmp / "Bell_extraction.tex").write_text(tex, encoding="utf-8")
        transcript = ""
        for name in MAIN:
            args = ["Bell_extraction.tex"] if name in ("layers", "separation") else []
            transcript += run(sys.executable, "-I", "-B", name + ".py", *args)
        compare("checks.txt", transcript, 1e-8)
        if not full:
            print("PASS: core Python checks only.")
            return

        other = tmp / "crosschecks"
        shutil.copytree(SCRIPTS / "crosschecks", other)
        (other / "ms.tex").write_text(tex, encoding="utf-8")
        for stage in CROSS:
            text = run(sys.executable, "-B", stage + ".py", cwd=other)
            compare("crosschecks/" + stage + ".txt", text, 1e-7 if stage == "dist" else 1e-8)

        for name in ("prefix", "smallq", "codes", "stab", "enum"):
            src = (SCRIPTS if name == "prefix" else other) / (name + ".cpp")
            binary = tmp / name
            run(os.environ.get("CXX", "g++"), "-std=c++17", "-O3",
                "-march=native", "-fopenmp", str(src), "-o", str(binary))
            if name == "prefix":
                compare("small.txt", run(binary, threads=workers))
                compare("eight.txt", run(binary, "eight", threads=workers))
            elif name == "enum":
                results = "".join(run(binary, str(n), str(int(n == 8)), threads=workers)
                                  for n in range(4, 9))
                compare("crosschecks/enum.txt", results)
            else:
                compare("crosschecks/" + name + ".txt", run(binary, threads=workers))
        print("PASS: main and independent implementations, including both enumerations.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="run only the seven core Python checks")
    args = parser.parse_args()
    verify(not args.quick)
