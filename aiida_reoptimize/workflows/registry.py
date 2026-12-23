"""Engine bindings for the optimizer facades."""

from importlib import import_module

ENGINES = {
    "crystal": ("aiida_reoptimize.workflows.crystal.evaluators", "LatticeProblem", ("output_parameters", "energy")),
    "fleur": ("aiida_reoptimize.workflows.fleur.evaluators", "LatticeProblem", ("output_scf_wc_para", "total_energy")),
    "fleur-relax": (
        "aiida_reoptimize.workflows.fleur.evaluators",
        "RelaxLatticeProblem",
        ("output_relax_wc_para", "energy"),
    ),
    "abacus-scf": (
        "aiida_reoptimize.workflows.abacus.evaluators",
        "AbacusSCFLatticeProblem",
        ("misc", "total_energy"),
    ),
    "abacus-relax": (
        "aiida_reoptimize.workflows.abacus.evaluators",
        "AbacusRelaxLatticeProblem",
        ("misc", "total_energy"),
    ),
}


def bind_engine(key):
    """Resolve an engine key to its evaluator workchain and output path."""

    module_name, class_name, path = ENGINES[key]
    return getattr(import_module(module_name), class_name), path
