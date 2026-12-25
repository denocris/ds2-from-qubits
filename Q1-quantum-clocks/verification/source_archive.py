"""Bundle one LaTeX entry point with its bibliography and shared source."""
import argparse
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "manuscript"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("driver", choices=["main", "jhep"])
    key = parser.parse_args().driver
    files = [key + ".tex", key + ".bbl", "abstract.tex", "acknowledgments.tex",
             "body.tex", "commands.tex", "metadata.tex", "refs.bib", "figures/signals.pdf"]
    if key == "main":
        files.append("preprint.bst")
    for folder in ("sections", "appendices", "figures"):
        files.extend(sorted(f.relative_to(PAPER) for f in (PAPER / folder).glob("*.tex")))
    if not (PAPER / (key + ".bbl")).read_text().strip():
        raise SystemExit("Compile the bibliography first.")
    out = ROOT / "build" / (key + "-source.zip")
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name in files:
            z.write(PAPER / name, name)
    print(f"Created {out.name}. Master file is {key}.tex.")


if __name__ == "__main__":
    main()
