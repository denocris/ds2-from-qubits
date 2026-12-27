# Programme-level entry points. Each research project keeps its own Makefile
# and stays runnable on its own; these targets only delegate.
# Variables given on the command line (e.g. PYTHON=..., LATEXMK=...) are
# passed through to the project Makefiles automatically.

HOST_PYTHON ?= python3
Q1 := Q1-quantum-clocks

.PHONY: q1-paper q1-verify q1-lean q1-check q1-archive integrity

q1-paper:
	$(MAKE) -C $(Q1) paper

q1-verify:
	$(MAKE) -C $(Q1) verify

q1-lean:
	$(MAKE) -C $(Q1) lean

q1-check:
	$(MAKE) -C $(Q1) check

# ZIP of Q1 only, built from tools/inventory/Q1-quantum-clocks.sha256.
# Output: dist/Q1-quantum-clocks-<label>.zip (label: Q1-v* tag, else commit).
q1-archive:
	$(HOST_PYTHON) tools/inventory.py archive $(Q1) $(if $(LABEL),--label $(LABEL))

# Verify the programme README and every project inventory.
integrity:
	$(HOST_PYTHON) tools/inventory.py check

# Q2 — Bell extraction
include q2-targets.mk
