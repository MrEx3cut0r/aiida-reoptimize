"""Static optimization workchains for CRYSTAL-based lattice problems."""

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
    """Bind the generic optimizers to the CRYSTAL lattice evaluator."""

    evaluator_workchain = LatticeProblem
    extractor_path = ("output_parameters", "energy")


class AdamOptimizer(BaseOptimizer, _AdamOptimizer):
    """Adam optimizer registered for CRYSTAL lattice optimization."""


class CDGOptimizer(BaseOptimizer, ConjugateGradientOptimizer):
    """Conjugate-gradient optimizer registered for CRYSTAL lattice optimization."""


class RMSpropOptimizer(BaseOptimizer, _RMSpropOptimizer):
    """RMSprop optimizer registered for CRYSTAL lattice optimization."""


class BFGSOptimizer(BaseOptimizer, _BFGSOptimizer):
    """BFGS optimizer registered for CRYSTAL lattice optimization."""


class PyMOOOptimizer(BaseOptimizer, PyMOO_Optimizer):
    """PyMOO-backed optimizer registered for CRYSTAL lattice optimization."""


class G3PCXOptimizer(
    FixedPyMOOAlgorithmMixin,
    BaseOptimizer,
    PyMOO_Optimizer,
):
    """Fixed G3PCX PyMOO optimizer for CRYSTAL lattice optimization."""

    fixed_algorithm_name = "G3PCX"


class NRBOOptimizer(
    FixedPyMOOAlgorithmMixin,
    BaseOptimizer,
    PyMOO_Optimizer,
):
    """Fixed NRBO PyMOO optimizer for CRYSTAL lattice optimization."""

    fixed_algorithm_name = "NRBO"
