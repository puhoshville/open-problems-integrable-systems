# Contributing

Solutions, partial results, counterexamples, corrections and reviews are all welcome.

## How to contribute a solution

1. **Choose a problem** in the [survey](survey/README.md) and open an issue saying that you work on it. This is not a reservation. It lets people find each other.
2. **Create the folder**: `python3 tools/new.py 4.13 pentagram-maps`.
3. **Write the formal statement first**, in `lean/Solution/Statement.lean`. A draft pull request with only the statement is welcome: it is much cheaper to correct a statement than a finished proof.
4. **Prove it**, with or without an agent.
5. **Review it yourself**, for example with two agents on different models, and write the results in `REVIEW.md`: how many critical findings, suggestions and nits there were, and how many were fixed. [AGENTS.md](AGENTS.md) says how. No critical finding may be left open above `draft`.
6. **Run** `python3 tools/check.py 4.13 --lean`, then `python3 tools/check.py --write`, and open a pull request.

A solution developed in a repository of its own can stay there. Then the folder here has only `README.md` and `problem.toml` with the address and the commit, as in [4.6](solutions/4.6-treschev-billiard/).

## Layout of a solution

| File | Purpose |
|---|---|
| `README.md` | The problem, the result, what Lean checks and what it does not |
| `problem.toml` | Status, authors, use of AI, names of the Lean theorems |
| `lean/Solution/Statement.lean` | The definitions and the statement. Imports only Mathlib, so it can be read alone |
| `lean/Solution/Main.lean` | The proof, `Solution.main : Solution.statement`. Split it into more files as needed |
| `REVIEW.md` | Results of your own review: findings by severity, fixed, rejected and open |
| `paper/` | The proof written for people: LaTeX with PDF, or Markdown. An annotated HTML version with notes and figures is welcome |
| `numerics/` | Optional experiments with their output. They are not part of the proof |

## Status

| Status | Meaning |
|---|---|
| `draft` | An argument or a plan. Not a claim that the problem is solved |
| `verified` | Lean checks the main theorem, with no `sorry` and only the axioms `propext`, `Classical.choice` and `Quot.sound` |
| `reviewed` | In addition, a named person who is not an author confirmed that the Lean statement says what the problem asks |
| `published` | In addition, it appeared in a refereed journal |

**Lean is required** for everything above `draft`. Lean proves the theorem that was written down. It cannot tell whether this is the theorem that was asked, so every README lists what lies outside the formal proof.

## Reviewing a statement

You do not need to read the proof. Open `Statement.lean` and check:

- Do the definitions mean what they usually mean?
- Are all hypotheses there, and is none of them impossible to satisfy?
- Does the statement answer the problem as worded, or only a part of it?

Write the answer in the pull request or in an issue. Reviewers are named in `problem.toml`.

## Authorship and AI

- You stay the author of your solution and are named in its folder.
- Say in `problem.toml` which AI systems were used and for what.
- The person who opens the pull request answers for its content, including what an agent wrote.
- Do not add papers or books that you may not redistribute. Link to them.

By contributing code you agree to release it under the [Apache License 2.0](LICENSE).
