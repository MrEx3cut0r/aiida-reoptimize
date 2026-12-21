# Spec Delta

## Purpose

Exposes aiida-reoptimize's static evaluator and optimizer workchains per calculation engine, so users reach them as engine namespaces with engine-free class names.

## ADDED Requirements

### Requirement: Engine namespaces
The workflows package SHALL expose each supported engine as a namespace importable directly from `aiida_reoptimize.workflows`.

#### Scenario: Importing the fleur namespace
- **WHEN** a user runs `from aiida_reoptimize.workflows import fleur`
- **THEN** the fleur engine's evaluator and optimizer workchains are accessible as attributes of `fleur`

#### Scenario: Importing the crystal namespace
- **WHEN** a user runs `from aiida_reoptimize.workflows import crystal`
- **THEN** the crystal engine's evaluator and optimizer workchains are accessible as attributes of `crystal`

### Requirement: Namespace-only public surface
The workflows package SHALL expose only engine namespaces, not flat per-class re-exports.

#### Scenario: Flat class re-exports are absent
- **WHEN** a user inspects the public names of `aiida_reoptimize.workflows`
- **THEN** only the engine namespaces are listed and no individual workchain class is re-exported

### Requirement: Engine-free class names
Public classes inside an engine namespace SHALL NOT embed the engine name; the engine context SHALL be carried by the namespace alone.

#### Scenario: Fleur class names carry no engine word
- **WHEN** a user reads the public names of the `fleur` namespace (e.g. `fleur.AdamOptimizer`, `fleur.LatticeProblem`)
- **THEN** no exposed name contains the word "Fleur"

#### Scenario: Crystal class names carry no engine word
- **WHEN** a user reads the public names of the `crystal` namespace (e.g. `crystal.AdamOptimizer`, `crystal.LatticeProblem`)
- **THEN** no exposed name contains the word "Crystal"

### Requirement: Engine namespace content
Each engine namespace SHALL provide the engine's lattice-problem evaluators and one optimizer workchain per supported algorithm, bound to that engine's evaluators.

#### Scenario: Fleur namespace content
- **WHEN** a user inspects the `fleur` namespace
- **THEN** it provides `LatticeProblem` and `RelaxLatticeProblem` evaluators and two optimizer families for Adam, CDG, RMSprop, BFGS, PyMOO, G3PCX, and NRBO: the default (SCF) family without a suffix (`AdamOptimizer`) and the relax family with the `Relax` suffix (`AdamRelaxOptimizer`)

#### Scenario: Crystal namespace content
- **WHEN** a user inspects the `crystal` namespace
- **THEN** it provides a `LatticeProblem` evaluator and optimizers for Adam, CDG, RMSprop, BFGS, PyMOO, G3PCX, and NRBO

### Requirement: Namespaced AiiDA entry points
The project SHALL register the static optimizer workchains as AiiDA workflow entry points whose names mirror the engine namespace form.

#### Scenario: Submitting by namespaced entry point
- **WHEN** a user submits a workchain to the AiiDA daemon by entry point name
- **THEN** names of the form `reoptimize.fleur.AdamOptimizer` and `reoptimize.crystal.AdamOptimizer` resolve to the corresponding workchain classes

#### Scenario: Legacy entry point names are gone
- **WHEN** a user looks up an entry point of the form `reoptimize.AdamFleurSCFOptimizer`
- **THEN** no entry point with that name is registered
