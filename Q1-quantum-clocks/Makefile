PYTHON ?= python3
LATEXMK ?= latexmk
PDFOPTS = -pdf -interaction=nonstopmode -halt-on-error -file-line-error

.PHONY: paper verify lean figure check jhep clean
paper:
	cd manuscript && $(LATEXMK) $(PDFOPTS) main.tex
	@if grep -Ei 'undefined (references|citations)|citation .* undefined|reference .* undefined|multiply defined|overfull .[hv]box' manuscript/main.log; then exit 1; fi
	cp manuscript/main.pdf paper.pdf

verify:
	$(PYTHON) verification/reproduce.py

lean:
	$(PYTHON) verification/check_lean.py

figure:
	cd manuscript/figures && $(PYTHON) ../../scripts/figure.py

check: paper verify lean

jhep:
	cd manuscript && $(LATEXMK) $(PDFOPTS) jhep.tex

clean:
	cd manuscript && $(LATEXMK) -C main.tex
	rm -rf build

.PHONY: preprint-zip jhep-zip
preprint-zip: paper
	$(PYTHON) verification/source_archive.py main

jhep-zip: jhep
	$(PYTHON) verification/source_archive.py jhep
