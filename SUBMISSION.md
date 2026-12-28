# Submission — Erdős #593 finite partial (census n = 11)

Signed: David Balsa <davidbp87@gmail.com>. Consent: yes.
AI disclosure: Muse (Meta) Spark 1.3 produced this work. David
authorised it and did not personally check it. Not peer reviewed.

Claim (finite partial; not a complete solution, not prize-eligible):
the number of labelled triple systems on 11 labelled points
(isolated points allowed) satisfying the Li/Petkov obligatory
criterion (linear; bridge incident to every hyperedge-node of the
Levi graph; every Berge cycle even) is exactly a(11) = 44753336,
extending a(10) = 3058001. By number of hyperedges m:
0:1, 1:165, 2:11550, 3:396550, 4:6392925, 5:34625745, 6:3326400
(no m ≥ 7). By support: 0:1, 3:165, 5:6930, 6:4620, 7:242550,
8:970200, 9:4225375, 10:21240450, 11:18063045.

The classification is Li's (arXiv:2606.24882) / Petkov's, cited not
reproved; reading a(11) as "obligatory" rests on it. Two independent
exact enumerations (lex order + lowlink bridges + fundamental cycles;
reverse lex + deletion-BFS bridges + simple-cycle enumeration), each
in checkpointed shards, plus a Python recount to n = 8,
support/binomial consistency and negative controls, in the
repository (see README.md). Novelty checked 2026-12-28 before
computing and before publishing (OEIS terms/b-files/Links,
Zenodo/DataCite, Erdős Problem a Day #593/#1177, teorth,
December-2026 claims): no census at n = 11 located; a negative
search is not proof of priority.
