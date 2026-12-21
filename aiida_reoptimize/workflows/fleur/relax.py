"""Static optimization workchains for FLEUR relax lattice problems."""

from .._common import (
    AdamOptimizer,
    BFGSOptimizer,
    ConjugateGradientOptimizer,
    FixedPyMOOAlgorithmMixin,
    PyMOO_Optimizer,
    RMSpropOptimizer,
    StaticOptimizerBinding,
)
from .evaluators import RelaxLatticeProblem


class BaseRelaxOptimizer(StaticOptimizerBinding):
    """Bind the generic optimizers to the FLEUR relax lattice evaluator."""

    evaluator_workchain = RelaxLatticeProblem
    extractor_path = ("output_relax_wc_para", "energy")


class AdamRelaxOptimizer(BaseRelaxOptimizer, AdamOptimizer):
    """Adam optimizer registered for FLEUR relax lattice optimization."""


class CDGRelaxOptimizer(BaseRelaxOptimizer, ConjugateGradientOptimizer):
    """Conjugate-gradient optimizer registered for FLEUR relax lattice optimization."""


class RMSpropRelaxOptimizer(BaseRelaxOptimizer, RMSpropOptimizer):
    """RMSprop optimizer registered for FLEUR relax lattice optimization."""


class BFGSRelaxOptimizer(BaseRelaxOptimizer, BFGSOptimizer):
    """BFGS optimizer registered for FLEUR relax lattice optimization."""


class PyMOORelaxOptimizer(BaseRelaxOptimizer, PyMOO_Optimizer):
    """PyMOO-backed optimizer registered for FLEUR relax lattice optimization."""


class G3PCXRelaxOptimizer(
    FixedPyMOOAlgorithmMixin,
    BaseRelaxOptimizer,
    PyMOO_Optimizer,
):
    """Fixed G3PCX PyMOO optimizer for FLEUR relax lattice optimization."""

    fixed_algorithm_name = "G3PCX"


class NRBORelaxOptimizer(
    FixedPyMOOAlgorithmMixin,
    BaseRelaxOptimizer,
    PyMOO_Optimizer,
):
    """Fixed NRBO PyMOO optimizer for FLEUR relax lattice optimization."""

    fixed_algorithm_name = "NRBO"
