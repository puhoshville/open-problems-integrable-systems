# Instructions for agents

This repository collects solutions of open problems in finite-dimensional integrable systems, each with a Lean 4 proof. Rules for people are in [CONTRIBUTING.md](CONTRIBUTING.md); they apply to you too.

## Where to look

- `survey/README.md`: table of all problems. The entry of problem N.M is in `survey/section-N.md`, under `### N.M`. Read only the entry you need.
- `solutions/<number>-<slug>/README.md`: what was done on a problem and what is missing.
- `solutions/_template/`: the layout of a new solution.

## Commands

```sh
python3 tools/new.py 4.13 pentagram-maps   # start a solution
python3 tools/check.py                     # fast checks, seconds
python3 tools/check.py 4.13 --lean         # build and list axioms, slow the first time
python3 tools/check.py --write             # refresh the table in README.md, do not edit it by hand
cd solutions/<folder>/lean && lake exe cache get && lake build
```

## Working rules

- **Use Lean to check yourself.** An argument that Lean has not accepted is a draft, however convincing it looks. Say so.
- **Use Python for quick computations**: test a claim on examples before you try to prove it. Keep scripts that matter in `numerics/` with their output. A computation is evidence, not a proof.
- **Statement first.** Write `Statement.lean` and let the person confirm it before the long proof. Do not weaken the statement later to make the proof pass; if it has to change, say so.
- **Never** use `sorry`, new axioms or `native_decide` in a result that you call verified.
- **Report honestly** what is proved, what is only tested and what you did not check. If you cite a paper, say whether you read the theorem or only the abstract.
