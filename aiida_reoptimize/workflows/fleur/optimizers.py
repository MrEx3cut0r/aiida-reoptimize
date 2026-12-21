"""Static optimization workchains for FLEUR SCF lattice problems."""

from .._common import AdamOptimizer as _AdamOptimizer
from .._common import BFGSOptimizer as _BFGSOptimizer
from .._common import (
    ConjugateGradientOptimizer,
    FixedPyMOOAlgorithmMixin,
    PyMOO_Optimizer,
    StaticOptimizerBinding,
)
from .._common import RMSpropOptimizer as _RMSpropOptimizer
from .evaluators import LatticeProblem


class BaseOptimizer(StaticOptimizerBinding):
    """Bind the generic optimizers to the FLEUR SCF lattice evaluator."""

    evaluator_workchain = LatticeProblem
    extractor_path = ("output_scf_wc_para", "total_energy")


class AdamOptimizer(BaseOptimizer, _AdamOptimizer):
    """Adam optimizer registered for FLEUR SCF lattice optimization."""


class CDGOptimizer(BaseOptimizer, ConjugateGradientOptimizer):
    """Conjugate-gradient optimizer registered for FLEUR SCF lattice optimization."""


class RMSpropOptimizer(BaseOptimizer, _RMSpropOptimizer):
    """RMSprop optimizer registered for FLEUR SCF lattice optimization."""


class BFGSOptimizer(BaseOptimizer, _BFGSOptimizer):
    """BFGS optimizer registered for FLEUR SCF lattice optimization."""


class PyMOOOptimizer(BaseOptimizer, PyMOO_Optimizer):
    """PyMOO-backed optimizer registered for FLEUR SCF lattice optimization."""


class G3PCXOptimizer(
    FixedPyMOOAlgorithmMixin,
    BaseOptimizer,
    PyMOO_Optimizer,
):
    """Fixed G3PCX PyMOO optimizer for FLEUR SCF lattice optimization."""

    fixed_algorithm_name = "G3PCX"


class NRBOOptimizer(
    FixedPyMOOAlgorithmMixin,
    BaseOptimizer,
    PyMOO_Optimizer,
):
    """Fixed NRBO PyMOO optimizer for FLEUR SCF lattice optimization."""

    fixed_algorithm_name = "NRBO"
