Rewrite the Physics Atlas #109 statement cleanly and self-contained, for Owner. Lacia (hc terminal t3g) coordinates; report to her with hc send t3g.

## Situation

The research session for #109 refuted the literal proposition. Owner made the original #109 normative by reference to Duch, arXiv:1906.00940v3, Definition 5.9. Its Coulomb phase (5.74) and scalar Weyl phase (5.75) have the opposite signs to those forced by the source's own Dollard modifier (5.57) and cutoff product (5.66). An independent GPT-6-Astra max review confirmed the refutation and classified it as a source sign slip inherited by the Atlas. The corrected intertwiners use ± (upper sign out) in the Coulomb factor and +e^2/2 in the scalar Weyl phase, with every other convention unchanged.

Lacia already made a first fix, commit 2ad5383 on branch fix/109-intertwiner-sign in the worktree /tmp/atlas-109-fix (your working directory). Owner rejected its form: it patches the old statement ("v3 fixed throughout, except ...", "Correction relative to v3", a "Revision of 2026-11-15" paragraph, a table of source sections as normative definitions) instead of rewriting the statement cleanly. Owner's words: 「你应该看看原来那题的怎么写。应该把题面改的干净和自包含一些，不是打补丁」.

## Model to follow

QCD2 #66 had the same kind of fault. Read its revision: commit 4d6e859, the current research/problems/66-adjoint-qcd2-sine-law.md, its record research/records/66-adjoint-qcd2-sine-law-review-2026-10-29.md, and upstream PR #2 (gh pr view 2 -R chimingchang/theoretical-physics-research-atlas). The #66 dossier states a clean proposition in its own words, with every object defined in the file: a short question paragraph, then "Specified proposition" with subsections for the model, sectors, limits and the conjecture, then baseline, significance, and a well-posedness and open-status check. History, the old proposition and the refutation live in the dated record, not in the statement.

## Task

1. Rewrite research/problems/109-qed-modified-scattering-adiabatic-limit.md in that style. Define in the file everything the proposition needs: the free Krein–Fock space, fields, charge density and pairing; BRST charge and physical quotient; the test domain D_2; allowed renormalization schemes and the Bogoliubov series; profiles, switching functions and sector input; asymptotic currents, Dollard modifiers, sector operator and the cutoff series; the Coulomb phase; the profile intertwiners with the correct signs; the conjecture with its quantifier order, the pullback convention for forms, and BRST descent. Where full transcription would be unreasonable (for example the ten time-ordered-product axioms), state them compactly but precisely and pin the source location. Write the intertwiners as the definition, not as a correction of v3. Keep the scope (scattering clauses only), quantifiers, ID, placement, precision A, ratings and Supported open status as they are; if you find a mathematical reason to change any of these, report it instead of changing it.
2. Check every transcribed formula against the source TeX: signs, factors of i and 2π, measures, normal ordering, Fourier and metric conventions, argument order. Source: /Users/Reiko/Project/Research/Topic/qed-infrared-scattering/research/qed-modified-scattering-adiabatic-limit/input/arxiv-1906.00940v3/source/ir_problem.tex. The Astra review is /tmp/atlas-109-review/review.md (with independent-sign.md beside it). The research claim is output/result.md and work/obstruction.md in the same research unit. Do not reproduce the source's other misprints: (5.41) has m^2 where m^4 is required, and the second line of (5.78) has the incoming sector factors misplaced.
3. Revise the dated record research/records/109-qed-modified-scattering-adiabatic-limit-review-2026-11-15.md and the synced index text (README.md, research/problems/README.md, research/hep-th-open-problems-significance-2026-09-28.md) so they fit the rewritten dossier. The record must keep the original proposition verbatim, the pinned research claim and the review findings. Match the repository's existing Markdown conventions.
4. Run python3 scripts/check_atlas.py and git diff --check. Then amend commit 2ad5383 so that the branch holds one clean commit on top of c239c9d. Update the PR body draft at /tmp/atlas-109-review/pr-draft.md to match.

## Boundaries

- Work only in /tmp/atlas-109-fix on branch fix/109-intertwiner-sign. Do not touch the main clone at /Users/Reiko/Project/Research/TopicRef/theoretical-physics--problem-atlas--chimingchang: the designer reads its main HEAD. Do not push, do not open a PR; Owner reviews first.
- The research repositories under /Users/Reiko/Project/Research/Topic are read-only.
- Do not start hc terminals or other agents.
- Use the repository's git identity as configured (noreply address); do not put any personal email in files or commits.

When done or stuck, run: hc send t3g "109 rewrite: <one-line status>. Commit: <hash>." Put longer notes in /tmp/atlas-109-review/rewrite-notes.md and mention that path.
