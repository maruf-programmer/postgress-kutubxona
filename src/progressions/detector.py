from typing import List, Union, Optional
from .arithmetic import arif
from .geometric import geom


def detect(seq: List[Union[int, float]]) -> Optional[Union[arif, geom]]:
    """
    Ro'yxatdan progressiya turini avtomatik aniqlash.
    
    Misol:
        p = detect([2, 5, 8, 11])  # -> arif(a1=2.0, d=3.0)
        g = detect([2, 6, 18, 54]) # -> geom(b1=2.0, q=3.0)
    """
    if len(seq) < 2:
        return None

    # 1. Arifmetik
    try:
        return arif.from_seq(seq)
    except ValueError:
        pass

    # 2. Geometrik
    try:
        return geom.from_seq(seq)
    except ValueError:
        pass

    return None


detect_progression = detect
