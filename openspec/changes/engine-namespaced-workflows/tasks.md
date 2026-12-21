# Tasks

## 1. Flatten the package layout

- [x] 1.1 Move `workflows/Optimization/fleur/` and `workflows/Optimization/crystal/` up to `workflows/fleur/` and `workflows/crystal/`, move `_common.py` to `workflows/_common.py`, and delete the `Optimization/` wrapper with its old `__init__.py`. Verify: `workflows/` contains only `__init__.py`, `_common.py`, `fleur/`, `crystal/`.
- [x] 1.2 Rename engine-worded modules: `fleur/FleurSCF.py` -> `fleur/scf.py`, `fleur/FleurRelax.py` -> `fleur/relax.py`, `fleur/fleur_evaluators.py` -> `fleur/evaluators.py`, `crystal/Crystal.py` -> `crystal/optimizers.py`, `crystal/crystal_evaluation.py` -> `crystal/evaluators.py`. Verify: `ls` shows no file name containing "Fleur" or "Crystal" under `workflows/`.

## 2. Rewire imports, classes, and package surface

- [x] 2.1 In `workflows/_common.py`, change the four `...`-prefixed imports to `..` (design D2). Verify: `python -c "import aiida_reoptimize.workflows._common"` succeeds.
- [x] 2.2 In `fleur/evaluators.py`, rename `FleurSCFLatticeProblem` -> `SCFLatticeProblem` and `FleurRelaxLatticeProblem` -> `RelaxLatticeProblem`, updating docstrings. Verify: `python -c "from aiida_reoptimize.workflows.fleur.evaluators import SCFLatticeProblem, RelaxLatticeProblem"` succeeds.
- [x] 2.3 In `fleur/scf.py`, import from `.evaluators` and `.._common` (design D2) and bind to `SCFLatticeProblem`. Verify: `python -c "from aiida_reoptimize.workflows.fleur.scf import AdamSCFOptimizer"` succeeds.
- [x] 2.4 In `fleur/relax.py`, import from `.evaluators` and `.._common` and bind to `RelaxLatticeProblem`. Verify: `python -c "from aiida_reoptimize.workflows.fleur.relax import AdamRelaxOptimizer"` succeeds.
- [x] 2.5 In `crystal/evaluators.py`, rename `CrystalLatticeProblem` -> `LatticeProblem`, updating the docstring. Verify: `python -c "from aiida_reoptimize.workflows.crystal.evaluators import LatticeProblem"` succeeds.
- [x] 2.6 In `crystal/optimizers.py`, import the three colliding generics as `_AdamOptimizer`, `_BFGSOptimizer`, `_RMSpropOptimizer` (design D3), import from `.evaluators` and `.._common`, and replace the two dead `BaseCrystalOptimizer` references with `BaseOptimizer`. Verify: `python -c "from aiida_reoptimize.workflows.crystal.optimizers import AdamOptimizer, G3PCXOptimizer, NRBOOptimizer"` succeeds.
- [x] 2.7 Write `fleur/__init__.py` and `crystal/__init__.py` re-exporting the public classes with `__all__`, and rewrite `workflows/__init__.py` to namespaces-only (design D4). Verify: `python -c "from aiida_reoptimize.workflows import fleur, crystal"` succeeds and no name in either `__all__` contains "Fleur" or "Crystal".

## 3. AiiDA entry points

- [x] 3.1 Rewrite all 24 `aiida.workflows` entries in `pyproject.toml` to `reoptimize.<ns>.<Class>` names with moved targets (design D5): 7 SCF, 7 Relax, 7 crystal optimizers, 3 lattice problems. Verify: every entry point's target module imports and its class attribute exists (e.g. `python -c "from aiida_reoptimize.workflows.fleur.scf import AdamSCFOptimizer"` for the `reoptimize.fleur.AdamSCFOptimizer` target), and no old `reoptimize.AdamFleur*`/`reoptimize.*Crystal*` string remains in `pyproject.toml`.

## 4. Docs and examples

- [x] 4.1 Update `docs/source/api/workflows.rst` autoclass/autofunction paths to the new modules and class names, keeping the page's section structure. Verify: no `workflows.Optimization` or `workflows.Evaluation` path remains in the file.
- [x] 4.2 Update `docs/source/getting-started.rst` to the namespace import form. Verify: the documented import `from aiida_reoptimize.workflows import fleur` matches the actual API.
- [x] 4.3 Update `docs/source/static-workflows.rst`: class table, entry point listings, and example imports to the new names. Verify: no old class or entry point name remains in the file.
- [x] 4.4 Update all 9 scripts under `examples/workflows/` to `from aiida_reoptimize.workflows import fleur` (or `crystal`) and the new class names. Verify: `grep -rn "FleurSCF\|FleurRelax\|workflows.Optimization" examples/` returns nothing.
- [x] 4.5 Build the docs. Verify: `sphinx-build docs/source docs/build` completes without errors.

## 5. Integration checks

- [x] 5.1 Repo-wide stale-name sweep and lint: `grep -rn "AdamFleur\|FleurRelax\|FleurSCF\|CrystalOptimizer\|CrystalLattice\|BaseCrystalOptimizer\|workflows.Optimization\|workflows.Evaluation"` over tracked files returns nothing (excluding `build/` and `openspec/`), and `ruff check` passes on the changed files.

## 6. Drop the SCF suffix from fleur names

- [x] 6.1 Rename `fleur/scf.py` -> `fleur/optimizers.py`; rename `BaseSCFOptimizer` -> `BaseOptimizer`, the seven `*SCFOptimizer` classes -> `*Optimizer` with aliased imports for the three collisions (design D3), and `SCFLatticeProblem` -> `LatticeProblem` in `fleur/evaluators.py`. Verify: `python -c "from aiida_reoptimize.workflows import fleur; fleur.AdamOptimizer; fleur.LatticeProblem"` succeeds and no public fleur name contains "SCF".
- [x] 6.2 Update `fleur/__init__.py` exports and the 8 fleur `aiida.workflows` entries in `pyproject.toml` (`reoptimize.fleur.AdamOptimizer`, ..., `reoptimize.fleur.LatticeProblem`), then regenerate the installed metadata. Verify: all 24 entry points load.
- [x] 6.3 Update consumers to the new fleur names: `docs/source/api/workflows.rst`, `docs/source/getting-started.rst`, `docs/source/static-workflows.rst`, `README.md`, and the 7 SCF example scripts under `examples/workflows/`. Verify: no `SCFOptimizer`, `SCFLattice`, or `fleur.scf` string remains in code, docs, or examples (external `FleurScfWorkChain` and the `output_scf_wc_para` port name excluded), and the docs build succeeds.

## Workflow follow-up

- Archive the change once review is satisfied, then verify the archived specs.
