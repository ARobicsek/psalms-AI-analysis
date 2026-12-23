# Ps 90: GLM placing diagrams while it wrote the verse notes (Session 424, removed design)

`run_trial.py` (frozen; see its docstring) reran GLM's verse draft, Carbon's read and GLM's edit with diagram
instructions in them. Total $2.21.

| Run | Cost | Diagrams written / used |
|---|---|---|
| first (English in the diagram, at most one a note) | $0.89 | 1 / 0 (refused by a bug, since fixed) |
| `run2_hebrew_only` (no limit, no English) | $0.57 | 0 |
| `run2_hebrew_only_edit2` (edit only, with a list of places) | $0.19 | 2 / 1 |
| `run2_hebrew_only_edit3` (edit only, the list with the Hebrew) | $0.57 | 3 / 3 |

Why it was dropped: the same draft, edited with the list, gave a v. 13 note that repeated the v. 11 note and lost two
points. Diagrams are now placed in the finished text (`src/agents/diagram_placer.py`). Two from the last run (vv. 11 and
16) are in the stored Ps 90 guide. The run outputs are kept locally, not in git.
