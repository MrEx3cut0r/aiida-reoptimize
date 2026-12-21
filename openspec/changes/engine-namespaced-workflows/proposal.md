# Proposal

## Why

Static workflow classes embed the engine name (`AdamFleurSCFOptimizer`, `CrystalLatticeProblem`), so every new engine or optimizer multiplies redundant names across a flat API. Grouping per engine namespace (`fleur.AdamOptimizer`, `crystal.AdamOptimizer`) makes the API read by engine and keeps class names engine-free. The move is already half-done on an uncommitted working tree, and `aiida_reoptimize.workflows` currently fails to import, so it must be completed now.

## What Changes

- **BREAKING** Flatten `workflows/Optimization/` into `workflows/`: `fleur/` and `crystal/` move up one level, `_common.py` becomes `workflows/_common.py`, and the `Optimization/` wrapper is removed.
- **BREAKING** Drop the engine word and the SCF suffix from module files: `FleurSCF.py` -> `optimizers.py`, `FleurRelax.py` -> `relax.py`, `fleur_evaluators.py` -> `evaluators.py`; `Crystal.py` -> `optimizers.py`, `crystal_evaluation.py` -> `evaluators.py`.
- **BREAKING** Drop the engine word from class names: `FleurSCFLatticeProblem` -> `LatticeProblem`, `FleurRelaxLatticeProblem` -> `RelaxLatticeProblem`, `CrystalLatticeProblem` -> `LatticeProblem`.
- **BREAKING** Drop the SCF suffix: the FLEUR SCF flavor is the unnamed default — `AdamSCFOptimizer` -> `AdamOptimizer` (likewise CDG, RMSprop, BFGS, PyMOO, G3PCX, NRBO), `BaseSCFOptimizer` -> `BaseOptimizer`; relax keeps its suffix (`AdamRelaxOptimizer`, `RelaxLatticeProblem`).
- **BREAKING** `aiida_reoptimize.workflows` exposes only the `fleur` and `crystal` namespaces; the flat per-class re-exports are removed.
- **BREAKING** AiiDA workflow entry points mirror the namespaces: `reoptimize.fleur.AdamOptimizer`, `reoptimize.crystal.AdamOptimizer`, ... (was `reoptimize.AdamFleurSCFOptimizer`, ...).
- Repair the moved code: dead relative imports (`..Evaluation.*`, `._common`), undefined `BaseCrystalOptimizer` references, missing package `__init__.py` files, and `_common.py`'s own imports after moving up one level.
- Alias the three colliding generic imports in `crystal/optimizers.py` and `fleur/optimizers.py` (`_AdamOptimizer`, `_BFGSOptimizer`, `_RMSpropOptimizer`) so exported names stay shadow-free.
- Update consumers mechanically (same structure, new names): `pyproject.toml` entry points, `README.md` static-workchains section, `docs/source/api/workflows.rst`, `docs/source/getting-started.rst`, `docs/source/static-workflows.rst`, and the example scripts under `examples/workflows/`.

## Capabilities

### New Capabilities
- `engine-workflows`: per-engine workflow namespaces (`fleur`, `crystal`) exposing evaluator and optimizer workchains with engine-free class names.

### Modified Capabilities

None. The existing `docs-site`, `changelog`, and `contributing-guide` specs state requirements at a level unaffected by these renames.

## Impact

- Code: the whole `aiida_reoptimize/workflows/` subtree. No other package changes; `base/`, `optimizers/`, `problems/`, `structure/` are untouched, and `structure/fleur_utils.py` is explicitly out of scope.
- API: all static-workflow import paths, class names, and AiiDA entry point names change. `from aiida_reoptimize.workflows import fleur, crystal` becomes the public surface.
- Users: docs pages and example scripts are updated in place to the new names.
- Risk: AiiDA stores workchain class paths in its database; processes submitted before the rename reference old paths and will not load their workchain classes afterwards. Accepted for this young project.
- No workchain behavior changes; only naming, layout, and import surface.
