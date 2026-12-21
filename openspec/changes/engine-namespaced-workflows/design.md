# Design

## Context

The refactor is half-done on an uncommitted working tree: evaluators moved out of the deleted `workflows/Evaluation/` into per-engine folders and optimizer classes were renamed engine-free, but the engine packages still sit under `workflows/Optimization/`, files keep engine-worded names, relative imports are dead, and `aiida_reoptimize.workflows` fails to import. All naming decisions were confirmed with the maintainer during exploration and follow-up revision: flatten physically, drop engine words everywhere, drop the SCF suffix (the SCF flavor is the unnamed default), alias exact import collisions, namespaces-only surface, entry point names mirroring the namespace.

Target tree:

    aiida_reoptimize/workflows/
    ├── __init__.py            # namespaces only
    ├── _common.py             # moved up one level
    ├── crystal/
    │   ├── __init__.py
    │   ├── evaluators.py      # LatticeProblem
    │   └── optimizers.py      # AdamOptimizer, BFGSOptimizer, ...
    └── fleur/
        ├── __init__.py
        ├── evaluators.py      # LatticeProblem, RelaxLatticeProblem
        ├── optimizers.py      # AdamOptimizer, ...  (SCF flavor, unnamed)
        └── relax.py           # AdamRelaxOptimizer, ...

## Goals / Non-Goals

**Goals:**

- `from aiida_reoptimize.workflows import fleur, crystal` as the only public surface.
- Every module file and public class inside an engine package free of the engine word.
- All broken imports repaired so the package imports cleanly again.

**Non-Goals:**

- No behavior change inside any workchain; no new engines, optimizers, or features.
- No changes outside `aiida_reoptimize/workflows/` except mechanical consumer updates (entry points, docs, examples). `structure/fleur_utils.py` stays as-is.

## Decisions

**D1 — Flatten, don't re-export in place.** `Evaluation/` was already dissolved into the engine packages, leaving `Optimization/` as a wrapper holding only `_common.py` and the two engine folders. Moving all three up one level keeps a shallow tree and removes a meaningless path segment. Alternative (keep the files nested and re-export the subpackages from `workflows/__init__.py`) was rejected: deeper path, two names for the same thing.

**D2 — Relative imports after flattening.** The moves shift dot depths by at most one level:

- `workflows/_common.py` (up one level): its four `...`-prefixed imports to `base` and `optimizers` become `..`-prefixed.
- `fleur/evaluators.py` and `crystal/evaluators.py`: the original `...base.Evaluation` imports work verbatim at the flattened depth (the intermediate nested position had broken them); only class renames apply.
- `fleur/optimizers.py`, `fleur/relax.py`, `crystal/optimizers.py`: evaluator import becomes `.evaluators` (same package), `_common` import becomes `.._common`; the dead `..Evaluation.*` and `._common` forms disappear with the rewrite.

**D3 — Alias only the exact collisions.** In `crystal/optimizers.py` and `fleur/optimizers.py` the exports `AdamOptimizer`, `BFGSOptimizer`, `RMSpropOptimizer` collide with their `_common` imports; those three are imported as `_AdamOptimizer`, `_BFGSOptimizer`, `_RMSpropOptimizer`. Non-colliding generic names (`ConjugateGradientOptimizer`, `PyMOO_Optimizer`, `FixedPyMOOAlgorithmMixin`, `StaticOptimizerBinding`) import plainly. Aliases over module-qualified bases (`_common.AdamOptimizer`): class headers stay short and the underscore marks generic bases at a glance.

**D4 — Namespace `__init__` surface.** `workflows/__init__.py` does `from . import crystal, fleur` with `__all__ = ["crystal", "fleur"]`. Each engine `__init__` re-exports its public classes with `__all__`. The `Base*` binding classes are not re-exported — matching the pre-refactor surface — and stay reachable by module (docs reference them by module path).

**D5 — Entry points mirror the namespace.** Every `aiida.workflows` entry point follows `reoptimize.<engine-ns>.<Class>`: 21 optimizers (e.g. `reoptimize.AdamFleurSCFOptimizer` -> `reoptimize.fleur.AdamOptimizer`, targets like `aiida_reoptimize.workflows.fleur.optimizers:AdamOptimizer`) and the 3 lattice problems (e.g. `reoptimize.CrystalLatticeProblem` -> `reoptimize.crystal.LatticeProblem`). AiiDA entry point names allow dots, so the daemon-facing name reads like the Python API.

**D6 — Consumers updated in place.** `docs/source/api/workflows.rst`, `docs/source/getting-started.rst`, `docs/source/static-workflows.rst` (including its entry-point listings), and the 11 scripts under `examples/workflows/` keep their structure; only paths, class names, and entry-point strings change, using the namespace import form.

## Risks / Trade-offs

- [AiiDA stores workchain class paths in its database] → previously submitted processes won't load their workchain classes after the rename. Accepted for this young project (see proposal Impact); no migration shim.
- [`PyMOOOptimizer` (exported by both engine namespaces) and `PyMOO_Optimizer` (generic base) differ by one character] → the alias rule keeps exactly-colliding imports apart; the underscore and docstrings distinguish the rest. Tolerated to keep the maintainer's chosen export names.
- [`workflows/` has no tests] → verification is import smoke checks (`aiida_reoptimize.workflows`, `fleur`, `crystal`, `_common` targets of every entry point) plus a docs build; no new tests, per the change's no-additions constraint.

## Migration Plan

Two atomic commits (the namespace rework, then the SCF-suffix drop), no compatibility shims. Users replace flat imports with the namespace form. Rollback is a revert of the commits.
