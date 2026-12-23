"""Static AiiDA workchains shipped with aiida-reoptimize."""

from . import crystal, fleur, optimizers

try:  # aiida-abacus is an optional dependency (extra ``abacus``)
    from . import abacus
except ImportError:  # pragma: no cover - depends on the installed extras
    __all__ = ["crystal", "fleur", "optimizers"]
else:
    __all__ = ["abacus", "crystal", "fleur", "optimizers"]
