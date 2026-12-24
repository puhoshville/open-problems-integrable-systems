# 5.3 — Smoothness and orbits of the bi-Lagrangian Grassmannian LG(V,J)

**The smoothness question was already solved elsewhere.** The proof is in
[`ipitchford/sharp-bilagrangian-smoothness`](https://github.com/ipitchford/sharp-bilagrangian-smoothness)
(12 September 2026), see [`PROOF.md`](https://github.com/ipitchford/sharp-bilagrangian-smoothness/blob/main/PROOF.md). We do not prove it again here.

**Problem.** "Find necessary and sufficient conditions for the bi-Lagrangian Grassmannian LG(V,J) to be a smooth algebraic
variety. Describe the partition of LG(V,J) into Aut(V,J)-orbits." ([2018 list](https://arxiv.org/abs/1804.03737), Problem 5.3)

**Answer to the first question.** The reduced variety LG(V,J) is smooth if and only if all Jordan blocks are 2×2. Kronecker blocks are
arbitrary. This was expected by [Kozlov, 2024](https://arxiv.org/abs/2409.09855), Remark 14.4.

**How far the proof is checked.** By its own description it is an unrefereed candidate, made with an AI system and without a formal proof.
We read it on 25 December 2026 and found no error, but did not check it line by line.

**What stays open.** The second question, the description of the orbits. That repository does not treat it.

## Files in this folder

Unfinished notes, not a claim of a solution: a draft of another argument in [`paper/proof.md`](paper/proof.md), its tests in `numerics/`, and a
statement without a proof in `lean/`. Work on them has stopped.
