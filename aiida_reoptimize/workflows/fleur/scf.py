"""Static optimization workchains for FLEUR SCF lattice problems."""

from .._common import (
    AdamOptimizer,
    BFGSOptimizer,
    ConjugateGradientOptimizer,
    FixedPyMOOAlgorithmMixin,
    PyMOO_Optimizer,
    RMSpropOptimizer,
    StaticOptimizerBinding,
)
from .evaluators import SCFLatticeProblem


class BaseSCFOptimizer(StaticOptimizerBinding):
    """Bind the generic optimizers to the FLEUR SCF lattice evaluator."""

    evaluator_workchain = SCFLatticeProblem
    extractor_path = ("output_scf_wc_para", "total_energy")


class AdamSCFOptimizer(BaseSCFOptimizer, AdamOptimizer):
    """Adam optimizer registered for FLEUR SCF lattice optimization."""


class CDGSCFOptimizer(BaseSCFOptimizer, ConjugateGradientOptimizer):
    """Conjugate-gradient optimizer registered for FLEUR SCF lattice optimization."""


class RMSpropSCFOptimizer(BaseSCFOptimizer, RMSpropOptimizer):
    """RMSprop optimizer registered for FLEUR SCF lattice optimization."""


class BFGSSCFOptimizer(BaseSCFOptimizer, BFGSOptimizer):
    """BFGS optimizer registered for FLEUR SCF lattice optimization."""


class PyMOOSCFOptimizer(BaseSCFOptimizer, PyMOO_Optimizer):
    """PyMOO-backed optimizer registered for FLEUR SCF lattice optimization."""


class G3PCXSCFOptimizer(
    FixedPyMOOAlgorithmMixin,
    BaseSCFOptimizer,
    PyMOO_Optimizer,
):
    """Fixed G3PCX PyMOO optimizer for FLEUR SCF lattice optimization."""

    fixed_algorithm_name = "G3PCX"


class NRBOSCFOptimizer(
    FixedPyMOOAlgorithmMixin,
    BaseSCFOptimizer,
    PyMOO_Optimizer,
):
    """Fixed NRBO PyMOO optimizer for FLEUR SCF lattice optimization."""

    fixed_algorithm_name = "NRBO"
