# Open problems in integrable systems: solutions checked in Lean

In 2018 Bolsinov, Matveev, Miranda and Tabachnikov published [a list of open problems in finite-dimensional integrable systems](https://arxiv.org/abs/1804.03737). This repository collects solutions of these problems. A solution counts only when its main theorem is proved in Lean 4, so nobody has to take the proof on trust. Until then it is listed as a draft.

It is set up for mathematicians who work together with AI agents. An agent proposes and formalizes, Lean checks, and people decide what is worth proving and whether the formal statement is the right one.

## Solutions

<!-- solutions:begin (written by tools/check.py --write) -->
| Problem | Answer | Status | Authors |
|---|---|---|---|
| [4.6 — Billiard locally conjugate to a rigid rotation (Treschev)](solutions/4.6-treschev-billiard/) | Yes, for every Diophantine angle | ✅ Verified in Lean | Dmitrii Pukhov |
| [5.9 — Polynomial integrable systems for quadratic Poisson brackets](solutions/5.9-quadratic-poisson-brackets/) | No as worded: counterexample in dimension 3 | 📝 Draft | Dmitrii Pukhov |
| [5.17 — Singularities of Φ for bi-Hamiltonian systems with recursion operator R](solutions/5.17-bihamiltonian-singularities/) | Partial: solved where the eigenvalues are distinct | 📝 Draft | Dmitrii Pukhov |
<!-- solutions:end -->

What each status means is in [CONTRIBUTING.md](CONTRIBUTING.md#status).

## Which problems are open

The [survey](survey/README.md) gives the status of all 69 problems as of December 2026: what is known, what is missing, and a possible first step. Good places to start:

- **[5.9](solutions/5.9-quadratic-poisson-brackets/)**: the proof is half a page and needs a Lean version. The best first contribution.
- **[5.17](solutions/5.17-bihamiltonian-singularities/)**: one part is written, the main case is open.
- **[4.13](survey/section-4.md#p4-13)**: a cheap experiment could refute the conjecture.
- **[5.16](survey/section-5.md#p5-16)** and **[5.13](survey/section-5.md#p5-13)**: the next case is a computer algebra problem.

## Bring your agent

```sh
git clone https://github.com/puhoshville/open-problems-integrable-systems
cd open-problems-integrable-systems
python3 tools/new.py 4.13 pentagram-maps    # creates solutions/4.13-pentagram-maps from the template
```

Then open the folder with Claude Code, Codex or another agent and tell it which problem you want to work on. The agent finds its instructions in [AGENTS.md](AGENTS.md). To check the result:

```sh
python3 tools/check.py 4.13 --lean          # builds the Lean project and lists the axioms it uses
```

You need Python 3.11 or later and [elan](https://github.com/leanprover/elan). Each Lean project downloads a compiled Mathlib and takes about 8 GB.

You do not have to write Lean yourself. If you know the mathematics, reading a formal statement and saying whether it matches the problem is just as valuable: see [reviewing](CONTRIBUTING.md#reviewing-a-statement).

## What is where

| Path | What it is |
|---|---|
| [`solutions/`](solutions/) | One folder per solution, all with the same layout |
| [`solutions/_template/`](solutions/_template/) | The layout to start from |
| [`survey/`](survey/README.md) | Status of all problems, with sources |
| [`tools/`](tools/) | `new.py` starts a solution, `check.py` checks it |
| [`AGENTS.md`](AGENTS.md) | Instructions for AI agents |

## License

Code is released under the [Apache License 2.0](LICENSE). The text of the papers and solutions belongs to their authors.
