# Instructions for agents

This repository collects solutions of open problems in finite-dimensional integrable systems, each with a Lean 4 proof. Rules for people are in [CONTRIBUTING.md](CONTRIBUTING.md); they apply to you too.

## Where to look

- `survey/README.md`: table of all problems. The entry of problem N.M is in `survey/section-N.md`, under `### N.M`. Read only the entry you need.
- `solutions/<number>-<slug>/README.md`: what was done on a problem and what is missing.
- `solutions/<number>-<slug>/WIP.md`: the state of unfinished work, if there is any on this computer.
- `solutions/_template/`: the layout of a new solution.

## Commands

```sh
python3 tools/new.py 4.13 pentagram-maps   # start a solution
python3 tools/check.py                     # fast checks, seconds
python3 tools/check.py 4.13 --lean         # build and list axioms, slow the first time
python3 tools/check.py --write             # refresh the table in README.md, do not edit it by hand
cd solutions/<folder>/lean && lake exe cache get && lake build
```

## How to work on a problem

These rules come from the work on [Treschev's billiard](solutions/4.6-treschev-billiard/), problem 4.6. The order is: literature, statement, paper proof with numerics, Lean, review, simplification, text for people.

### Keep the state in `WIP.md`

A long session loses its context, and the next one, or another agent, starts from files. After each step write in `WIP.md` in the folder of the solution: the goal, what is proved and where, what is left, the next step, and what you are not sure about. Rewrite it instead of adding to the end, and read it first when you continue.

Git ignores `WIP.md`, so it exists only on this computer. What others need, such as the result, the gaps and the rejected approaches, goes to the README.

### 1. Literature

- Read the sources of the closest papers in full, not their abstracts or somebody's summary. Find the exact step where the known method fails: this is where a new idea is needed.
- Read the original statement of the problem by its author. Later papers often change coordinates, signs or normalization.
- Write in the README what you searched, when, and what you could not open. Say "we found no proof", not "there is no proof".

### 2. Statement

This is the main risk. Lean checks the proof, not that the theorem is the one that was asked.

- Compare every definition, hypothesis and quantifier with the original text, one by one. List the differences, even those that look harmless.
- Check that the statement is not empty or trivial: the hypotheses can be satisfied, and no cheap example proves the conclusion.
- If the source has numbers (a table, first coefficients), compute the same numbers from your definitions and compare.
- Use Mathlib definitions. Search Mathlib before you define anything, above all what enters the statement. Each definition of your own is one more thing for a reader to check.
- Put the statement in `Statement.lean` and show it to the person before the long proof. Never weaken it silently to make the proof pass.
- If you prove an equivalent form, the passage from the original problem to this form is part of the proof. Formalize it, or list it under "Not checked by Lean".

### 3. Search for a proof

- Work on paper first. Before you try to prove a claim, try to break it with a quick computation or a counterexample search in Python. Test the key lemma separately, and include a case where it must fail.
- When you are stuck, do not push the same idea further. Write down several different approaches and give each to its own subagent, in parallel. Ask each for a proof, or for the concrete reason why the approach fails. Then compare and continue with the best one.
- Keep the rejected approaches and the reasons in the solution's README, so that nobody repeats them.
- A computation is evidence, not a proof. Keep the scripts that matter in `numerics/` with their output.

### 4. Lean

- Go to Lean as soon as the paper proof is written. Until Lean accepts it, it is a draft, however convincing it looks. Say so.
- Start with the new and most doubtful lemma, not with the easy parts. Then check the joints: lemmas that are each correct may still not fit together.
- Split the proof into small files. Check one file with `lake env lean <file>`, and run the full `lake build` at the end of a step. After changing a file, build the modules that import it.
- If a proof times out, split it into lemmas. Do not raise `maxHeartbeats` first.
- **Never** use `sorry`, new axioms or `native_decide` in a result that you call verified. Check with `#print axioms`.
- When a step is finished, update `WIP.md` (see below).

### 5. Independent review

- Give the result to two fresh subagents at the same time, on two different strong models (for example the latest Claude Opus and Claude Fable). Give both the same task, and do not tell them your conclusions or let them see each other's work.
- Ask them to assume that nothing is right, to derive every formula again, to compare the Lean statement with the original problem, to test numerically with their own code, and to look hardest at what Lean does not cover.
- Check each objection yourself before you change anything. Reviewers make mistakes too.
- After the corrections, send the new parts for a second round: new errors appear in new text.
- Ask separately for an attempt to disprove the theorem.
- Ask for a severity of each finding: **critical** (the result, the statement or a step of the proof is wrong or missing, or the text claims more than is proved), **suggestion** or **nit**.
- Write the outcome in `REVIEW.md`: who reviewed which commit, how many findings of each severity were found, fixed, rejected and left open, and every critical one in words. Do not hide the rejected ones, give the reason.
- Agents do not replace a specialist. Say in the README whether a person has read the proof.

### 6. Simplify

The first correct proof is rarely the simple one, and Lean does not tell you that it can be shorter. Do this pass several times, before writing the final text.

- Ask of every construction, change of coordinates and auxiliary norm: is it needed, or can a choice made earlier remove it?
- Give each main lemma to its own subagent with the task to simplify it, and one more agent the proof as a whole. Ask them to mark each proposal as proved, tested or conjectured.
- Combine the proposals yourself: they may contradict each other. Then recompute all estimates, have the new proof reviewed, and update Lean. Until then, say that Lean checks the previous version.

### 7. Text for people

Agents write proofs that are correct and hard to read. Plan time for this step.

- State the problem and the result first, then the idea in plain words: what fails in the known method and what fixes it. Estimates come after that.
- One letter has one meaning. Introduce a symbol where it is first needed and say what it is. Do not open a section with a list of ten definitions.
- Put important formulas on their own line. Add a figure if there is geometry.
- Do not write "clearly" or "by direct computation" without a hint. Leave the names of Lean files to one section at the end.
- Claim in the title, abstract and introduction only what is proved.
- Test the text: give a fresh subagent only the text and ask it to retell the idea, to say where each hypothesis is used, and to mark the first place where it got lost. Rewrite those places. The person should then read it too: models follow dense computations more easily than people do.

**Annotated version.** Offer the person a web page with the full text of the paper plus notes in plain words, figures and small interactive models. It is the easiest way for a person to understand the proof and to check it.

- Make it one HTML file that opens without a server, in `paper/` next to the PDF. If your tool has artifacts, use them for drafts and keep the final page in the repository.
- Mark the notes clearly as notes. The text and formulas of the paper stay the same as in the LaTeX source.
- Generate the page from the LaTeX source and keep the notes in separate files, so that the page can be rebuilt after each change. An example is [`paper/html`](https://github.com/puhoshville/treschev-billiard/tree/main/paper/html) of 4.6.
- Put a note where a reader stops: a new object, a change of coordinates, the main lemma. Compute the figures from the real formulas, and check the numbers in the notes.

## Reports to the person

Separate what Lean checked, what is proved on paper, what is only tested numerically, and what you did not check. If you cite a paper, say whether you read the theorem or only the abstract. Name the weakest place yourself.
