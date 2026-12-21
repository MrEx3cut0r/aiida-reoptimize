"""Static AiiDA workchains shipped with aiida-reoptimize."""

from . import crystal, fleur

try:  # aiida-abacus is an optional dependency (extra ``abacus``)
    from . import abacus
except ImportError:  # pragma: no cover - depends on the installed extras
    __all__ = ["crystal", "fleur"]
else:
    __all__ = ["abacus", "crystal", "fleur"]
