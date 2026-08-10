"""
Progressions - Eng sodda va qisqa sintaksisli progressiya hisoblash kutubxonasi.
"""

from .arithmetic import (
    arif,
    Arif,
    ArithmeticProgression,
    an,
    sn,
)
from .geometric import (
    geom,
    Geom,
    GeometricProgression,
    bn,
    sn_geom,
    sinf,
    pn,
)
from .detector import (
    detect,
    detect_progression,
)

__version__ = "0.1.0"
__all__ = [
    "arif",
    "Arif",
    "geom",
    "Geom",
    "detect",
    "an",
    "sn",
    "bn",
    "sn_geom",
    "sinf",
    "pn",
    "ArithmeticProgression",
    "GeometricProgression",
    "detect_progression",
]
