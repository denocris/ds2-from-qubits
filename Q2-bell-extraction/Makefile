PYTHON ?= python3
TEX = pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex

.PHONY: paper verify quick figure check clean archive preprint-zip lean lean-regression

paper:
	cd manuscript && $(TEX) && bibtex main && $(TEX) && $(TEX)
	$(PYTHON) verification/package.py audit
	cp manuscript/main.pdf paper.pdf

figure: paper

verify:
	$(PYTHON) verification/reproduce.py

quick:
	$(PYTHON) verification/reproduce.py --quick

check: paper verify lean lean-regression

lean:
	$(PYTHON) verification/check_lean.py

lean-regression: lean
	$(PYTHON) verification/test_statements.py

preprint-zip: paper
	$(PYTHON) verification/package.py source

archive: check
	$(PYTHON) verification/package.py project

clean:
	rm -f $(addprefix manuscript/main.,aux bbl blg log out pdf toc synctex.gz fls fdb_latexmk)
	rm -f build/Q2-Bell-Extraction-LaTeX.zip build/Q2-Bell-Extraction-GitHub.zip
