# Good research practice in theoretical physics

**Edition 1.1 · 27 December 2026**

Read this guide before starting or resuming research. Apply the same scrutiny to your own reasoning, a collaborator’s proposal, an AI-generated argument and a referee’s verdict. State uncertainty plainly. When your assessment changes, identify the evidence that changed it.

## 1. Keep the original question in view

At the outset, record two sentences in the working notes. Keep them visible across drafts and carry them into each new session.

- **Question.** What physical question are we trying to answer, and in which regime?
- **Goal.** What would count as an answer, including a negative result? Which stronger question lies outside the scope?

Keep the preferred hypothesis separate. Refuting it may answer the question.

**Before each iteration**, reread those sentences. Name the unresolved step and explain how the proposed calculation, proof or test could change the answer. If you cannot make that connection, record the idea separately and return to the main problem.

**After each iteration**, complete this short assessment, even if the attempt failed.

> Our original question was …. We can now conclude … under …. The remaining gap is …. The next decisive test is ….

If the question is answered, say so and stop expanding the scope. If evidence warrants a different question, preserve the original wording, record what remains unanswered and explain the proposed change. An AI assistant should obtain the researcher’s agreement before replacing the goal.

## 2. State and challenge each claim

Give each central claim a stable identifier. Record its precise statement and quantifiers, definitions, assumptions, regime, physical consequence and a result that would overturn it.

1. **Check prior work.** Read the relevant primary sources. Verify the exact statement, hypotheses and bibliographic details. Search alternative terminology and opposing arguments. State the difference from the closest result. An incomplete search leaves priority open.
2. **Expose the reasoning.** Distinguish identities, cited theorems, assumptions, approximations and gaps. Specify conventions, orders of approximation, order of limits and error control. If a new assumption enters, explain how it narrows the claim.
3. **Test substance.** Check that the assumptions can hold together. Trace the conclusion back through the premises to detect circularity. Identify which step uses the physical model and what follows from definitions alone.
4. **Try to defeat it.** Check dimensions, signs, symmetries, normalization, limiting cases, tunable constants and regulator dependence where relevant. Seek competing explanations. For a uniqueness claim, try to construct two admissible models with the same input data and different predictions.
5. **Calibrate the conclusion.** Distinguish necessity, sufficiency, compatibility and interpretation. Name the nearest stronger claim that remains unsupported. Check that the title, abstract and conclusions answer the original question within the demonstrated regime.

## 3. Check the evidence

- **Calculation.** Set predictions, metrics and tolerances before confirmatory tests. Label exploratory searches and confirm findings on fresh cases. Preserve failures and explain revised thresholds. Try an independent approach and disclose shared assumptions.
- **Controls.** Introduce a known error in a disposable copy. Verify rejection for the intended reason and success after restoration. A single example that survives relaxing an assumption cannot establish that the assumption is redundant.
- **Formal proof.** Translate definitions and theorem statements back into physics. Inspect hidden premises, consistency, placeholders, trusted computation and axiom dependencies. Compare statements against reviewed baselines. Identify the modelling steps left outside the proof.
- **Scope.** Distinguish analytical proofs, formal results, exact finite checks, samples, numerics and conjectures. Link each claim to its evidence and limitations. Report checks you actually performed with enough detail to repeat them. Attribute checks reported by others.

## 4. Prepare a referee handoff for every version

With every new output version, including partial drafts and small corrections, supply three items outside the manuscript.

1. **Change and status.** Identify the baseline, what changed, what it changes about the answer to the original question and which checks passed, failed or were not run.
2. **Attachments.** List exact filenames, separating essential and optional materials. Identify missing inputs. For a manuscript, include the matching PDF and reproducible sources when available.
3. **Short prompt.** Tailor the request to the version. Keep it neutral and omit earlier verdicts.

> Review [version] independently. What does [result] establish about [original question]? Check [specific step] and its assumptions. Report any gap, its location and consequence, what you reproduced and what remains unchecked.

Replace the brackets before delivery. Record the response to each finding and retest affected claims. The author decides when to send the material.
