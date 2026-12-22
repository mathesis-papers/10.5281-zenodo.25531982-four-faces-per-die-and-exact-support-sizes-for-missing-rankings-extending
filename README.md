# Four faces per die and exact support sizes for missing rankings: Extending Babson et al. for the ranking problem of Bozóki, Csató and Temesi

**Authors:** Haobo Ma, Wenlin Zhang

For Problem 5 of Bozóki, Csató and Temesi (arXiv:2611.23308v1, §5, p. 6, (7)), we sharpen the finite criterion of Babson et al. (2024, arXiv:2407.20226v1, Theorem 5.3 and Lemma 5.4) to four faces per die by varying two laws together. For profiles with a missing ranking, Bozóki, Csató and Temesi give two necessary inequalities in (13). After relabelling, their Theorem 12 shows that these bounds together with a third inequality suffice when v2=0 and v5 v6>0 in their order (7). For v2=0 we prove necessity of the third inequality without support restrictions and extend sufficiency to v5 v6=0. For every realizable profile with a missing ranking, we determine the minimum total support and attain it by reweighting a subset of any finite realization.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25531983](https://doi.org/10.5281/zenodo.25531983)
- Concept DOI: [https://doi.org/10.5281/zenodo.25531982](https://doi.org/10.5281/zenodo.25531982)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [bozoki-csato-temesi-2026-ranking-profile](https://mathesis-omega-research.apps.chrono-ai.fun/papers/bozoki-csato-temesi-2026-ranking-profile?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Four faces per die and exact support sizes for missing rankings: Extending Babson et al. for the ranking problem of Bozóki, Csató and Temesi. Mathesis, version 3. https://doi.org/10.5281/zenodo.25531983

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/44cadff65a186c7b2fc65790b1fe9e76c42651ab/D5/S3/Combinatorics/Dice/RankingProfileRealization.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/44cadff65a186c7b2fc65790b1fe9e76c42651ab/D5/S3/Combinatorics/Dice/RankingProfileRealization.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/44cadff65a186c7b2fc65790b1fe9e76c42651ab/D5/S3/Combinatorics/Dice/RankingProfileRealization.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/44cadff65a186c7b2fc65790b1fe9e76c42651ab/D5/S3/Combinatorics/Dice/RankingProfileRealization.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/44cadff65a186c7b2fc65790b1fe9e76c42651ab/D5/S3/Combinatorics/Dice/RankingProfileRealization.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
