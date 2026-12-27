# ds2-from-qubits research project standard

**Edition 1.1.0 · 27 December 2026 · Proposed for new projects**  
Repository [denocris/ds2-from-qubits](https://github.com/denocris/ds2-from-qubits) · Quantum information, geometry and spacetime

Before starting or resuming research, read both RESEARCH-METHODOLOGY.md and this standard in full. Keep them at the repository root or attach both in chat. The methodology governs scientific reasoning. This standard governs project structure and delivery. Record the edition used in each project README. This edition sets defaults for future work. It does not rename existing files, change historical tags or claim that earlier projects conform.

**The test of a good release** is whether an independent physicist can extract one folder, understand the question and its limits, trace each result to its evidence, reproduce the checks, build the paper and cite the exact version without access to the chat or the rest of the repository.

**Reading guide** — Use §§1–2 for a new question, §§3–5 for a draft, §§6–7 for verification and integration, and §§8–9 for a release. Section 10 explains how to adopt changes. If you have the companion QN-START.md, fill it in instead of editing this standard.

**Two entry points.** Root `AGENTS.md` directs visitors to the appropriate project. Each `Qn-slug/AGENTS.md` explains that paper and its evidence. A visitor can inspect a standalone deposit without programme files. Link the local guide near the top of the project README so readers can find it even if their assistant does not discover it automatically.

## 1. Start a project

Copy the text below into a new chat. Replace the bracketed fields. Give the assistant the project brief and any existing work. For a repository agent, point it to this file instead of pasting it again.

<!-- prompt-start -->
> Read RESEARCH-METHODOLOGY.md and RESEARCH-STANDARD.md in full and use it as the project standard for ds2-from-qubits. My project is [Q number and existing folder or proposed slug]. The physical question is [question]. The starting materials are [attachments or paths]. Today's task is [explore, develop, review, prepare a release, or integrate].
>
> First inspect what exists. Preserve prior work and report missing inputs precisely. State the physical observable or information being compared, the assumptions, the strongest relevant prior result you can verify, and a concrete test that might defeat our proposal. Separate established results from conjectures. For packaging, skip the research phase, preserve the approved science and identify any concern separately.
>
> Follow the common manuscript layout, README, verification inventory, Make targets and release procedure. Start only the parts appropriate to the current stage. Keep the project independently usable. Maintain a short record of decisions, evidence and unresolved issues so another researcher can resume without this chat. Give me the editable TeX when there is a draft. With every new output version, including a partial draft or minor update, give the version and changes, actual check status, exact filenames to attach and a short neutral referee prompt.
>
> Never invent results, approvals, identifiers, licences or successful checks. Preserve other projects and local edits. Do not commit, tag, push, upload, publish or contact a referee without my authorization. Before finishing, distinguish work completed, tests passed, failures, unexecuted checks and the next decision.
<!-- prompt-end -->

### Naming and decisions

Throughout this document, `Qn` means an uppercase Q and the actual positive integer, and `qn` is its lowercase form. Replace both tokens, `slug` and `X.Y.Z` everywhere. Preserve assigned project numbers and existing directory names. A working title can change without renaming a folder.

| Item | Rule | Example only |
|---|---|---|
| Project folder | `Qn-short-kebab-slug/` | `Q3-relative-entropy/` |
| Root commands | `make qn-<task>` | `make q3-paper` |
| Root integration | `qn-targets.mk` and `.github/workflows/qn-checks.yml` | `q3-targets.mk` and `.github/workflows/q3-checks.yml` |
| Release version | Plain version in citation and deposit | `1.0.0` |
| Project tag and archive | `Qn-vX.Y.Z` and `Qn-vX.Y.Z.zip` | `Q3-v1.0.0` and `Q3-v1.0.0.zip` |

**Fixed across projects** — folder roles, first-page layout, README section order, evidence categories, command meanings, version naming and the release checks.  
**Chosen for each paper** — physical question, scientific structure, notation, authorship, licences, journal, data, relevant verification methods and tested tool versions.

A journal requirement or explicit author decision may override a default. Record each exception once in the README under *Project status and deviations*, with its reason and effect. Preserve the journal class and any required bibliography style. A change to this standard is a deliberate new edition. Existing projects keep their recorded edition until a separately reviewed migration.

## 2. Research and review

### Work in stages

| Stage | Produce | Proceed when |
|---|---|---|
| Question | A one-page brief and a concrete prediction, example or obstruction | A reader can say what a negative answer would mean |
| Investigation | A reference comparison, definitions, examples and counterexample attempts | The distinction from known work is precise or novelty is marked unresolved |
| Draft | Modular TeX, a PDF if buildable, a result inventory and the relevant checks | Each central claim has a status and a traceable argument |
| Independent review | Frozen snapshot, reviewer instructions, list of findings and responses | The author can inspect unresolved issues and the effect of every change |
| Release candidate | Complete project, submission sources, reviewable PDF, integration files and validation report | A clean extraction passes the applicable checks and the human read-through is recorded |
| Publication | Authorized version tag, exact project ZIP, deposit and public links | The archived files and declared version agree |

Begin with the brief, not an empty imitation of a finished paper. Keep a working note outside the release folder, for example `work/Qn/STATUS.md` in a private workspace. Record date, baseline version, decisions, open issues, results challenged, last commands and next experiment. Do not publish private referee correspondence, unapproved notes or conversation transcripts.

### Scientific method and review

Apply RESEARCH-METHODOLOGY.md §§1–3. Maintain a stable claim ID across revisions. Record the question, claim, assumptions, decisive test and scope in the working notes. Update the inventory and summary when a result changes. The author remains responsible for the paper.

**Every version** ends with the handoff in RESEARCH-METHODOLOGY.md §4, even for an incomplete draft, a single revised file or a small correction. Include a short change and test summary, exact essential and optional attachment filenames and a neutral prompt adapted to the change. Never imply that an unavailable file is attached. For a manuscript review, supply the matching PDF and complete reproducible source snapshot when available. Preserve the reviewed bytes and hashes. Keep private verdicts out of the first independent review. The handoff does not itself authorize sending anything.

For every finding record **ID · location · independent assessment · action or reason for no change · test · residual risk**. Recheck affected statements, downstream proofs and baselines. Seek fresh scrutiny for changed science. A typography correction needs a layout check. Do not silently convert a packaging task into a scientific revision.

## 3. One independent project folder

The repository root contains the programme README, Makefile, AGENTS.md, RESEARCH-METHODOLOGY.md, RESEARCH-STANDARD.md, QN-START.md, project folders, individual make fragments and workflows. Put only project inputs under the project folder. Use relative paths. Neither building nor checking the extracted project may require a sibling project, root Python module or personal directory.

| Path inside `Qn-slug/` | Responsibility |
|---|---|
| `AGENTS.md` | First-visit physics guide and evidence map. Required for every new project and included in its complete ZIP and manifest |
| `README.md`, `CITATION.cff`, `Makefile`, `.gitignore` | Human entry point, citation, command interface and local exclusions |
| `LICENSE` or `LICENSES/`, with a README scope table | Approved terms by component and required third-party notices. Resolve rights before release |
| `paper.pdf`, `SHA256SUMS` | Approved compiled PDF and project-relative file inventory, both tracked for the release |
| `manuscript/main.tex`, `preamble.tex`, `metadata.tex`, `frontmatter.tex`, `commands.tex` | Driver, style, values, first-page presentation and mathematical notation, all inside `manuscript/` |
| `manuscript/abstract.tex`, `body.tex`, `acknowledgments.tex`, `refs.bib` | Abstract text, ordered inputs, acknowledgment text and central bibliography |
| `manuscript/sections/`, `manuscript/appendices/`, `manuscript/figures/` | Numbered sections, lettered appendices, figure sources and required graphics |
| `scripts/`, `scripts/requirements.txt`, `.python-version` | Scientific programs, tested dependencies and interpreter when applicable. Put independent implementations in `scripts/crosschecks/` |
| `verification/README.md`, `verification/package.py` | Authoritative result inventory, reproduction and packaging documentation, manifest and archive implementation |
| `verification/reproduce.py`, `verification/data/`, `verification/expected/` | Single computational entry point, immutable input fixtures, checked reference outputs and certificates where applicable |
| `lean/README.md`, `lean/lean-toolchain`, `lean/*.lean` | Formal scope, exact toolchain, sources and any Lake configuration and dependency lock when used |
| `verification/check_lean.py`, `verification/test_statements.py` | Proof compilation, dependency audits, reviewed statement comparisons and negative tests when Lean is used |
| `build/`, `.venv/` | Disposable local products and environment, ignored and excluded from release archives |

Keep only relevant directories. An analytical paper still has a result inventory and documented evidence limits. Use the actual framework if different from Lean. Never pad a release with dummy proofs, empty certificates, generated success logs or a placeholder DOI.

### Project AGENTS.md

Start the local guide with the first substantive draft. Keep it roughly one page. Write for a physicist's assistant arriving without conversation history. It should answer the following questions in order.

| Heading | Required content |
|---|---|
| Physical question | Which quantities are fixed, what can change, which observer or comparison matters, and in what regime? |
| Main results | Two to four precise statements or open targets. Link each to its section, equation or theorem and to the relevant proof or program. Give one tempting overstatement to avoid |
| How to check | Project-relative working directory, exact setup link and commands, smallest useful test, expected outcome, full checks and prerequisites. Identify commands that rewrite files |
| Limits and citation | What is formal, analytical, sampled or unresolved? Where is the inventory? Which version is being read and how is it cited? |

Point to canonical files instead of duplicating derivations or installation scripts. Give analytical readers a path even if they cannot run code. A research draft can have unresolved targets. Never fill these with guesses. Refer to project-local files only for standalone reproduction. Add this guide to the packager's explicit inputs, check its links in a clean extraction and update it alongside changed claims or commands. Merge existing repository instructions deliberately. Never overwrite them to install a template.

## 4. Manuscript house style

Use the shared Q1/Q2 preprint appearance by default. Keep a copy of every required nonstandard class or style in the project when redistribution is permitted. Document how to obtain any other required dependency. Keep the same science in journal and public versions. Never maintain two hand-edited bodies.

### One place for each decision

| Change | Edit here |
|---|---|
| Title, author list, affiliations, contact, paper date, keywords or archive DOI | `manuscript/metadata.tex` only for TeX values |
| How the title, DOI, abstract, keywords and contents are printed | `manuscript/frontmatter.tex` |
| Margins, fonts, links, equation numbering, theorem environments | `manuscript/preamble.tex` |
| Domain-specific symbols and operators | `manuscript/commands.tex` |
| Section order, acknowledgments and appendices | `manuscript/body.tex` |
| References, including the archive citation when cited | `manuscript/refs.bib` |

Use a plain title for PDF metadata and a typeset title for the page if mathematics or intentional breaks require it. Store the archive **version DOI** as a bare identifier in `\ArchiveDOI`. Leave it empty before reservation. Keep the star in the sample `\newcommand*` so the empty-value test works. The driver contains no literal DOI, author, date or title. Bibliography and machine-readable metadata may need literal copies. Check them against the canonical value automatically. Do not use the project DOI for the paper's journal DOI.

### Copy-ready preprint files

Each file below lives under `manuscript/`. Replace all bracketed examples. The starter is deliberately single-author. Adapt the author block to approved authors and affiliations without changing authorship order. A fixed date makes builds independent of the computer clock.

**`metadata.tex`**

```tex
\newcommand{\PaperTitleText}{[Plain paper title]}
\newcommand{\PaperTitle}{\PaperTitleText}
\newcommand{\AuthorName}{[Approved author name]}
\newcommand{\AuthorAffiliation}{[Approved affiliation]}
\newcommand{\AuthorEmail}{[Approved email]}
\newcommand{\PaperDate}{[Day Month Year]}
\newcommand{\PaperKeywords}{[Keywords]}
\newcommand*{\ArchiveDOI}{}
```

**`main.tex`**

```tex
\documentclass[11pt,a4paper]{article}
\input{metadata}
\input{preamble}
\input{commands}
\begin{document}
\input{frontmatter}
\input{body}
\clearpage
\phantomsection
\addcontentsline{toc}{section}{References}
\begingroup\small
\bibliographystyle{unsrt}
\bibliography{refs}
\endgroup
\end{document}
```

**`preamble.tex`**

```tex
\usepackage[margin=25mm,top=23mm,bottom=24mm]{geometry}
\usepackage[T1]{fontenc}
\newcommand{\DoNotLoadEpstopdf}{}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,amsthm,booktabs,graphicx,xcolor}
\definecolor{bluegreen}{rgb}{0.02,0.28,0.33}
\definecolor{copper}{RGB}{146,71,22}
\usepackage[colorlinks,linkcolor=bluegreen,citecolor=bluegreen,
  urlcolor=bluegreen,pdfauthor={\AuthorName},
  pdftitle={\PaperTitleText},pdfkeywords={\PaperKeywords}]{hyperref}
\setlength{\emergencystretch}{2em}
\setlength{\parskip}{1.1pt}
\raggedbottom
\clubpenalty=10000
\widowpenalty=10000
\numberwithin{equation}{section}
\setcounter{tocdepth}{1}
\setcounter{secnumdepth}{2}
\makeatletter
\renewcommand*\l@section{\@dottedtocline{1}{0em}{2.0em}}
\makeatother
\newtheorem{thm}{Theorem}
\newtheorem{lem}{Lemma}
\newtheorem{prop}{Proposition}
\newtheorem{cor}{Corollary}
\theoremstyle{remark}
\newtheorem*{rem}{Remark}
```

**`frontmatter.tex`**

```tex
\pdfbookmark[1]{Title and abstract}{title}
\begin{center}
{\LARGE\bfseries \PaperTitle\par}
\vspace{1.15em}
{\large \AuthorName\par}
\vspace{.3em}
{\small\itshape \AuthorAffiliation\par}
{\small\href{mailto:\AuthorEmail}{\texttt{\AuthorEmail}}\par}
\vspace{.55em}
{\small \PaperDate\par}
\ifx\ArchiveDOI\empty\else
  \vspace{.4em}
  {\small\href{https://doi.org/\ArchiveDOI}
    {Zenodo archive: \ArchiveDOI}\par}
\fi
\end{center}
\begin{abstract}
\input{abstract}
\end{abstract}
\noindent{\small\textbf{Keywords.}\quad \PaperKeywords\par}
{\small\tableofcontents}
\clearpage
```

**`body.tex`** — a starting order. Choose meaningful result headings and add or merge sections as the argument requires.

```tex
\input{sections/01-introduction}
\input{sections/02-setup}
\input{sections/03-results}
\input{sections/04-discussion}
\section*{Acknowledgments}
\input{acknowledgments}
\clearpage
\appendix
\input{appendices/A-verification}
```

Create each referenced input. Put section headings inside section and appendix files. Keep `abstract.tex` and `acknowledgments.tex` as prose only. An unused `commands.tex` may contain a comment. Add packages for diagrams only when used. The portable starter uses numeric citations in order of appearance. If retaining a project or journal style, ship its required files and test its DOI rendering. With `unsrt`, use a printable `note` containing a literal `\url{https://doi.org/...}` for the archive when appropriate. A bare BibTeX `doi` field may not appear in the rendered bibliography.

### How to tell the physics story

- **Abstract.** State the question, system, method, strongest quantitative or logically precise result and its scope. Avoid unexplained project labels and claims of priority without evidence.
- **Introduction.** Move from the physical puzzle to what is known, the precise gap, the proposed test and the answer. Present the main result and a limit early. Distinguish prior work and include a short guide to the argument.
- **Setup and results.** Define the observable, states, conventions and allowed operations before using them. Put the key equation beside its interpretation. Separate hypotheses, proof and consequences. Retain the main physical mechanism in the text even when technical details move to an appendix.
- **Discussion.** Return to the opening question. State what is forced, what remains indistinguishable and which additional observable or assumption could resolve the ambiguity. Identify a concrete open test.
- **Acknowledgments and appendices.** Confirm roles, funding, software and actual AI assistance with the author. Never inherit names of models, elapsed times, experience claims or declarations from a different project. Give assumptions, implementation details and the exact boundary of formal and computational checks in a named appendix.
- **Layout.** Aim for title, date, archive link when available, abstract, keywords and compact contents on page one. Let contents continue when needed. Inspect page breaks and figures at reading size. Use stable labels such as `sec:setup`, `thm:bound`, `eq:response`, `fig:protocol` and `app:verification`. Resolve human-readable numbers from the final build.

## 5. The public README

Use the following headings in this order. The first screen should let a physicist identify the paper, understand the question and open the PDF. Replace all instructions in brackets. Delete unavailable links while keeping the corresponding scope statement. Links must work both on GitHub and after extraction. Use GitHub math delimiters `$...$` and `$$...$$` and avoid paper-specific macros.

```markdown
# [Exact paper title]

[Author names in paper order] · [Affiliations] · [Contact]  
[Project ID] · [Draft or version] · [Archive DOI link only when available]

[First visit for AI assistants](AGENTS.md) · [Paper](paper.pdf) · [LaTeX](manuscript/main.tex) · [Bibliography](manuscript/refs.bib) · [Evidence](verification/README.md) · [Code](scripts/) · [Proofs](lean/README.md)

## Physical question

[Ask one concrete question. Explain the setting and observable in plain language.]

## Main results

[Put the central result first. Give its equation, assumptions and physical meaning.
Follow with the strongest limitation or counterexample. Identify prior results.]

## Reading and checking the paper

| ID | Claim and domain | Section and equation or theorem | Evidence and link | Limit |
|---|---|---|---|---|
| R01 | [Precise statement] | [Number and linked TeX source] | [Proof or check] | [What remains outside] |

## Physical interpretation and limitations

[What follows for geometry or quantum information? Which stronger claim fails
or remains open? What observation would discriminate between alternatives?]

## Verification and formal scope

[Summarize analytical, computational and formal coverage separately.
Link to the detailed inventory. State exactly what was left unverified.]

## Reproduce from a clean checkout

[Give the working directory, OS, tools and versions, install commands,
pre-build checksum command, make paper, make verify, make lean when applicable,
make check, expected success messages, resources and troubleshooting.]

## Citation and archive

[Distinguish citing the paper from citing the versioned project.
Link CITATION.cff, the tag and the deposit when available.]

## Rights and attribution

[Map each component to its approved terms and credit external material.]

## Project status and deviations

[Research stage, standard edition, declared exceptions and outstanding limits.]
```

The README summarizes the inventory. Keep detailed reproduction recipes, full output tables and theorem lists in the verification and proof directories. Check every linked path, fragment, equation, theorem, section and figure against the final source and PDF. Never retain example numbers from a sibling project.

## 6. What counts as evidence

Maintain one row per **claim and evidence method** in `verification/README.md`. A claim can have several rows. Record the manuscript label and current printed number separately. Cross-link the same stable ID from the README and proof inventory.

| ID | Statement and hypotheses | TeX label and printed location | Evidence type | Source, command or declaration | Acceptance criterion and limits |
|---|---|---|---|---|---|
| R01 | [Quantified claim] | [Label and number] | Analytical | [Proof location] | [Inputs and open dependencies] |
| R01 | [Encoded subclaim] | [Same or narrower location] | Formal, conditional | [Module and theorem] | [Assumed bridge to the physics] |

Use only the categories justified by the evidence.

| Category | Required account |
|---|---|
| Analytical | Printed derivation, assumptions, cited inputs and any steps still conjectural |
| Formal | Exact theorem type, formal definitions, assumptions, dependencies and correspondence with the printed statement. Mark a narrower result or assumed bridge explicitly |
| Exact finite | Domain and completeness of enumeration or certificate, integer or rational arithmetic, and independently checkable witness |
| Numerical | Algorithm, precision, reference, metric, tolerances and convergence or error checks |
| Sampled | Sampling rule, seed, number of cases, range and exclusions. No universal inference |
| Conjecture or interpretation | Supporting evidence and a potential falsifier. Keep distinct from proved statements |

**Example of the distinction.** A theorem about an abstract entropy table may be completely proved in Lean. Applying it to a quantum state can still depend on a paper proof that the table obeys the required conditions. Report both steps. No percentage of “the paper verified” follows from a theorem count.

### Computation

- Pin tested interpreters, packages, compilers and flags. Give a clean installation recipe and document supported systems, time, memory, seeds and thread counts. Keep pure TeX builds independent of scientific packages. A virtual environment is one way of isolating dependencies.
- Bundle redistributable inputs. For external data give the exact version, provenance, licence, retrieval instructions and checksum. State any access barrier that limits independent reproduction. Preserve genuinely independent implementations and disclose shared routines.
- Resolve file paths relative to the project. Build into a fresh temporary directory. Reject missing inputs, failed subprocesses, unexpected shapes, missing cases, NaNs, infinities and out-of-range values. Return nonzero on failure, including when Python assertions are disabled.
- Use exact comparison where promised. Otherwise specify the norm, units and justified thresholds before evaluation, for example $|x-x_{\rm ref}|\leq a+r|x_{\rm ref}|$. Include a meaningful near-zero absolute bound. Keep reference outputs read-only during ordinary checks. A baseline change needs an explanation, a reviewed diff and new independent evidence.
- Test the checker itself in a disposable copy. Change a witness, remove one case or exceed a tolerance. Verify that it fails for the intended reason. A quick check must advertise anything it skips.

### Formal work

Assess formalization at the start of every project. Prioritize a central nontrivial argument, including a concrete example showing the hypotheses can hold. If there are no proof files, say so plainly and identify the gap. If formalization was requested and remains unfinished, report it as unfinished.

1. Pin the exact toolchain and imports. Include source, configuration and lock files. Rebuild cleanly without relying on local compiled objects.
2. Inventory every advertised declaration, its type, underlying definitions, implicit assumptions, manuscript link, proof dependencies and unformalized physical inputs. Inspect both directions of an equivalence when claimed.
3. Reject placeholders such as `sorry` and `admit`, undeclared axioms and unexpected dependencies. For Lean, collect `#print axioms` reports for every advertised theorem. The default accepted foundational dependencies are `propext`, `Classical.choice` and `Quot.sound`. Explain and explicitly review any deviation, including extra trust introduced by computation.
4. Compare definitions, structures and theorem types with independently reviewed reference statements. A clean axiom report cannot detect a conclusion smuggled into the hypotheses. In disposable copies test a contradictory assumption and a premise that supplies the conclusion. Confirm the intended checker rejects each change even when compilation succeeds.
5. Keep proof baselines independent of routine builds. A reviewer must check the formal-to-paper correspondence after meaningful changes. Use equivalent checks for another proof assistant.

## 7. Build, integration and automation

These are requirements for a new implementation. The example fragments below do not install targets in an existing checkout. From inside the project use local targets. At the repository root prefix each one with `qn-`. Document required tools for each target separately.

| Local command | Contract |
|---|---|
| `make paper` | Build from clean TeX inputs with bibliography and sufficient passes. Audit references, link destinations, citations and layout, then update `paper.pdf` only on success |
| `make verify` | Run the complete computational suite through `verification/reproduce.py` when present. Include independent checks |
| `make lean` | When present, rebuild formal proofs, audit declarations and dependencies and run the statement regression tests |
| `make figure` | Regenerate scientific figures when applicable. TeX-only diagrams may delegate to `paper` |
| `make quick` | Optional clearly labeled subset |
| `make check` | Run the paper build and all applicable computational, proof, regression, figure and documentation checks. Report omissions explicitly |
| `make manifest` | Intentionally regenerate the reviewed project inventory from current release inputs. Do not silently run this inside checks |
| `make integrity` | Verify exact inventory coverage and hashes against the untouched distribution, without rewriting files |
| `make preprint-zip` | Produce and test the self-contained LaTeX ZIP under `build/` |
| `make archive` | Verify the frozen inventory first, check an isolated copy, then package the original approved bytes under `build/`. No Git or sibling project required |
| `make clean` | Remove known disposable outputs only. Preserve tracked PDF, inputs, proof sources, manifests, expected outputs and personal files |

Use `make` with syntax compatible with the supported macOS and Linux setups, and use real tabs for recipes. Support `PYTHON=...` and document compiler or TeX overrides. A paper build may use pdfLaTeX with shell escape disabled, BibTeX, then at least two more pdfLaTeX passes until stable. Record any other engine. Stop on unresolved references, undefined citations, duplicate labels or unreviewed output defects. Do not compare release PDF hashes to freshly compiled PDFs from different environments as a test of scientific equivalence.

### Repository integration

Keep `qn-targets.mk` at the repository root. Add exactly one `include qn-targets.mk` after the existing root default goal, outside any conditional. Preserve the programme's existing `integrity` target. Replace the tokens below, listing only implemented targets. In particular `qn-integrity` is local to this project.

```make
Qn_TASKS := paper verify lean figure check manifest integrity preprint-zip archive clean
Qn_TARGETS := $(addprefix qn-,$(Qn_TASKS))
.PHONY: $(Qn_TARGETS)
$(Qn_TARGETS):
	$(MAKE) -C Qn-slug $(patsubst qn-%,%,$@)
```

Only the workflow goes in `.github/workflows/qn-checks.yml`. Use the following header after substitution. Supply actual jobs for the project's tools. Never ship this header alone.

```yaml
name: Qn checks
"on":
  push:
    branches: [main]
    tags: ["Qn-v*"]
    paths: ["Qn-slug/**", ".github/workflows/qn-checks.yml", "qn-targets.mk", "Makefile"]
  pull_request:
    paths: ["Qn-slug/**", ".github/workflows/qn-checks.yml", "qn-targets.mk", "Makefile"]
  workflow_dispatch:
permissions:
  contents: read
defaults:
  run:
    working-directory: Qn-slug
```

Separate jobs for manuscript, computation and formal proofs where applicable. Include a release check for untouched archive integrity and metadata on the matching project tag. Do not require a regenerated release manifest on each exploratory edit. On tag pushes GitHub ignores path filters, so use the explicit project tag pattern. Checkout steps and action input paths use the repository layout. Run steps above start inside the project. Install only the dependencies needed by each job, pin tested tools, set timeouts and never publish as a side effect.

Preserve unrelated projects, the shared README and root default target. If a programme inventory also exists, check its documented rules. Propose the minimal compatible update separately. Do not introduce two competing lists of project files. Test root delegation with `make -n qn-check` and then run the real checks in a disposable copy. A dry run only shows the recipe.

## 8. Citation, DOI and rights

### Metadata ownership

Use one authoritative value per fact. The final validation must compare every copy. If the values differ, resolve the conflict before packaging.

| Fact | Authority | Check against |
|---|---|---|
| Paper title, authors, affiliations, contact and manuscript date | Approved `metadata.tex` | PDF, PDF properties, README and paper citation |
| Archive title, creators, resource type and version | Approved release metadata in `CITATION.cff` where supported | Deposit, README, BibTeX archive entry, tag and ZIP name |
| Archive version DOI | The actual Zenodo record or reserved draft for this project version | `\ArchiveDOI`, title-page hyperlink, archive citation, CFF top-level DOI and README |
| Paper DOI and arXiv identifier | Verified article or preprint record | Paper citation and published links only |
| Rights by component | Author-approved scope and third-party terms | Licence files, README, CFF and deposit |
| Verification status | Logs and inventory for this exact snapshot | README, claims in paper and report |

Use CFF 1.2.0 and validate against its schema. If CFF describes the software supplement, use `type: software`, the supplement's title, actual creators, version string and archive DOI at the top level. Include an explicit citation message. Put the paper under `preferred-citation` only if it is the intended preferred citation, with its own status, title and authors. Omit an unavailable paper DOI. For a different research output choose a schema-supported description and explain the scope. Validate the YAML structure as well as the factual content.

Never inherit MIT, a Creative Commons grant or any author approval from Q1 or Q2. Check code, generated data, proof texts, manuscript, figures and third-party items separately. Do not select a blanket licence that misrepresents a mixed archive. Explain restrictions unambiguously and resolve uncertain permissions with the author. Do not insert archive DOIs into standard licence text.

### Creating the deposit

Use an independent project deposit. Do not activate automatic whole-repository deposition. If publication has not been authorized, prepare the field values and stop before external action.

1. For a new deposit without an existing DOI for that object, use Zenodo's DOI reservation option in the draft before building the final PDF. Reuse an existing reservation for the same object. The article DOI belongs to the article. Keep a reserved DOI labeled as reserved until publication.
2. Enter creators in approved order, verified affiliations and identifiers, project-specific title, actual publication date, version without the project prefix, language, keywords, a short description of contents and limits, resource type matching the object being deposited, rights and access conditions. Link the exact repository tag or project subtree when available. Describe related papers separately. Do not invent a journal reference.
3. Put the version DOI into `metadata.tex`, update the other metadata copies, compile and inspect the clickable PDF link before freezing the snapshot. A reserved DOI may not yet resolve publicly. Keep a concept DOI for all versions separate from the version-specific citation.
4. Upload the exact approved project ZIP. If offering a separate preview PDF, extract it from that ZIP and verify identical bytes. Check the draft preview, record, version, files, rights and links before publication. After authorized publication verify the landing page and downloaded bytes.
5. For later corrections, distinguish deposit metadata from changed files. Preserve published tags. An edit on the development branch does not alter a deposited ZIP. For a new archival snapshot use a new version, record the change and repeat the workflow. Do not describe a newer local PDF as byte-identical to an older deposited one.

**Suggested short description**

> Reproducibility materials for “[paper title]” by [authors], version [version]. The archive includes [actual contents]. It supports [specific results] under [assumptions]. [One sentence identifying the limits of the checks.] Start with README.md and the verification inventory. [Brief rights statement.]

## 9. Freeze, validate and deliver

### Keep one release ZIP

For each release use a single canonical filename, `Qn-vX.Y.Z.zip`, for the complete GitHub project handoff and Zenodo deposit. It contains exactly one top-level folder, `Qn-slug/`. Avoid competing “Final”, “New” and “Latest” variants. Archive preparation must work without Git. A pushed tag identifies a snapshot and does not create a local ZIP.

| Deliverable | Required content |
|---|---|
| `Qn-vX.Y.Z.zip` | Complete project including local AGENTS.md, approved PDF, TeX, references, scripts, checks, proofs where available, expected outputs, citation, rights, configuration, hidden files and internal manifest |
| `Qn-vX.Y.Z.zip.sha256` | External digest of that exact ZIP, computed after packaging |
| `Qn-vX.Y.Z-LaTeX.zip` | Only submission inputs with `main.tex` at ZIP root, all required local files, `refs.bib` and generated `main.bbl` for BibTeX. Test an independent build |
| `Qn-vX.Y.Z.pdf` and `README.md` | Byte-for-byte copies of the final project PDF and README for convenient review |
| `Qn-vX.Y.Z-Integration.zip` | Only the hidden workflow path, root make fragment and `INTEGRATION.md` with a minimal include instruction and safe merge prompt |
| `Qn-vX.Y.Z-Validation.md` | Environment, baseline, commands, findings, exceptions, output digests and the required referee handoff for this version |

For draft reviews use an unambiguous draft label in place of a release tag. Provide editable TeX with every manuscript handoff. Label a flattened reading copy clearly if supplied. Never substitute a partial project ZIP for a complete one. An integration ZIP cannot replace a project.

### Release order

- [ ] **Confirm inputs.** Check the author-approved baseline, outstanding referee findings, scope, credits, permissions, project number, version and DOI status. Inspect local changes. Preserve unrelated work. If the source is missing, request the complete relevant snapshot and label any reconstruction.
- [ ] **Build.** In a clean candidate folder run the applicable checks and build the submission ZIP. Review the final PDF and links. Compare extracted text, equations, figures, reference numbering and rendered pages with the approved paper. Explain every intended difference. Record environmental metadata differences separately.
- [ ] **Freeze.** Review the exact release paths, then generate `SHA256SUMS` once. List every distributed regular file except the manifest itself using sorted project-relative paths and SHA-256. Include tracked dotfiles and check for unexpected extras. Exclude local environments, outputs under `build/`, Git internals, caches, personal paths, credentials, private reviews and OS junk. Reject unsafe paths, symlinks, duplicate names and case collisions. Fail on missing files. Do not regenerate the baseline to make a failed check pass.
- [ ] **Package.** Run `make integrity` before rebuilding. Run `make archive`. Preserve the original ZIP and PDF. Generate the ZIP checksum outside the archive. Keep published products together in a version-specific delivery directory outside the project. If integrated, use repository `dist/Qn-vX.Y.Z/` for this collection.
- [ ] **Extract afresh.** Check the ZIP entries before extraction. Verify checksums and file-set completeness before any command that can rewrite the PDF. In a disposable clean extraction install the documented tools and run `make clean`, `make check` and `make preprint-zip`. Also compile a clean extraction of the LaTeX ZIP by itself. Compare the rebuilt papers with the frozen one. Investigate any substantive difference.
- [ ] **Review integration.** Inspect the integration ZIP with `unzip -Z1` to see hidden paths. Merge in a disposable checkout, check the root default and all project targets, verify CI configuration and confirm no unrelated changes. Record actual hosted CI status separately from local tests.
- [ ] **Obtain human approval.** Supply the exact candidate, validation report and known limits. Share an explicit file list and a neutral review prompt. Distinguish readiness for review from approval to publish.
- [ ] **Only when authorized**, commit the approved files, create the project-specific tag, verify the project subtree at that tag against the manifest and the ZIP, and push only the intended changes. Verify CI for that commit. Publish the exact reviewed ZIP on Zenodo. Record the tag, commit, version DOI, archive checksum and verification date outside the frozen payload. If a tag and ZIP disagree, stop and reconcile before depositing.

### Operator quick reference

Run commands inside the new project folder after implementing the targets. These commands illustrate the new standard and do not assume Q1 or Q2 has been migrated.

```sh
# Typesetting only, including after a DOI edit
make paper

# Candidate preparation after installing the documented dependencies
make check && make preprint-zip

# After review of the inputs and final PDF
make manifest && make integrity && make archive
```

For macOS, from the directory containing the finished ZIP, substitute its actual name. The last two commands check the new sidecar and show the paths, including dotfiles.

```sh
archive=Qn-vX.Y.Z.zip
shasum -a 256 "$archive" > "$archive.sha256" &&
shasum -a 256 -c "$archive.sha256" &&
unzip -Z1 "$archive"
```

On Linux the corresponding checksum tool is `sha256sum`. Inside the untouched extraction run `make integrity`. To inspect just the recorded file hashes manually use `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`. These manual checks alone do not catch extra files.

### Validation report template

Record candidate ID, standard edition, date, exact environment, tool versions, source baseline, comparison method, changes and limitations. Use **PASS**, **FAIL**, **NOT RUN** or **N/A**. A missing required tool is NOT RUN. N/A means that the method has no role in this project, with a reason. Do not report a release as fully verified when a required test failed or was skipped.

| Check | Command or inspection | Status | Evidence, scope and remaining issue |
|---|---|---|---|
| Approved manuscript comparison | | | |
| Clean modular and submission builds | | | |
| Internal links, numbered references and PDF links | | | |
| Numerical, exact and independent programs | | | |
| Formal statements, axiom reports and negative tests | | | |
| CFF, DOI and licence scope | | | |
| Archive contents, hidden paths, checksums and exclusions | | | |
| Standalone extraction and reproduction | | | |
| Root integration and unrelated projects | | | |
| Hosted CI and deposit verification | | | |

End with exact referee attachment filenames, a short neutral prompt, the most consequential open issue, the next decision and whether anything external happened.

### Local integration prompt

> Integrate the complete [project ZIP] and its separate [integration ZIP] into my local ds2-from-qubits checkout. Inspect repository instructions, the default Make goal and existing or uncommitted files first. Inspect archive paths, unpack outside the checkout and verify the untouched inventory. Compare trees before merging. Preserve local-only work and stop on conflicting edits. Add only this project, its workflow, its root make fragment and the single include if needed. Do not replace a project with an integration archive. Test in a disposable checkout, verify the default goal and report the diff and test status. Do not change other projects or the shared README. Do not commit, tag, push or publish.

## 10. Scope and maintenance

The starting points were the Q1 preprint driver and PDF, the programme Makefile conventions, and the Q2 manuscript, README, proof inventory, packaging and integration materials. This is a proposed common design, not an audit of every file in both repositories. In particular, the separate front matter, shared preamble, standardized archive name and local manifest targets are forward-looking decisions.

To migrate a historical project, first freeze its existing sources and PDF. In a separate change, map its existing commands and metadata, compare before and after, and preserve the original release. Do not renumber equations, change scientific claims or alter an archived tag for visual uniformity.

When revising this standard, record the change in the edition history, test the TeX example with and without a DOI, test the root delegation example and check the relevant service documentation. Keep project-specific decisions local unless they genuinely improve future projects.

### External references

- [Zenodo · Reserve a DOI](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/)
- [Zenodo · Manage versions](https://help.zenodo.org/docs/deposit/manage-versions/)
- [GitHub Actions · Workflow syntax and filters](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Citation File Format · Schema guide](https://github.com/citation-file-format/citation-file-format/blob/main/schema-guide.md)

**Edition history** — 1.1.0 adds the required research methodology, local agent guides and a referee handoff for every version. Edition 1.0.0 introduced the common preprint layout, evidence inventory, independent review procedure, project command interface and single-project archiving workflow.
