# Include this file after the default target in the root Makefile.
Q2_PROJECT_TARGETS := q2-paper q2-verify q2-check q2-archive q2-preprint-zip q2-figure q2-quick q2-clean q2-lean q2-lean-regression
.PHONY: $(Q2_PROJECT_TARGETS)
$(Q2_PROJECT_TARGETS):
	$(MAKE) -C Q2-bell-extraction $(patsubst q2-%,%,$@)
