from typing import List, Union, Iterator, Optional
import math


class geom:
    """
    Geometrik progressiya (qisqa nom: geom).
    
    Misol:
        g = geom(b1=3, q=2)  # 3, 6, 12, 24, ...
        g(5)    # 5-had -> 48
        g[5]    # 5-had -> 48
        g.sn(5) # 5 ta had yig'indisi -> 93
        g.pn(4) # 4 ta had ko'paytmasi -> 5184
    """

    def __init__(self, b1: float, q: float):
        if b1 == 0:
            raise ValueError("b1 nol bo'lishi mumkin emas!")
        self.b1 = float(b1)
        self.q = float(q)

    @classmethod
    def from_terms(cls, m: int, bm: float, k: int, bk: float) -> "geom":
        """Ikkita haddan progressiyani topish: geom.from_terms(2, 6, 4, 24)"""
        if m == k:
            raise ValueError("m va k bir xil bo'lishi mumkin emas!")
        if m < 1 or k < 1:
            raise ValueError("Had indeksi kamida 1 bo'lishi kerak!")
        if bm == 0 or bk == 0:
            raise ValueError("Hadlar 0 bo'lishi mumkin emas!")

        power = k - m
        ratio_powered = bk / bm

        if power % 2 == 0 and ratio_powered < 0:
            raise ValueError("Juft darajali nisbat manfiy bo'lishi mumkin emas!")

        if ratio_powered < 0:
            q = - ((-ratio_powered) ** (1.0 / power))
        else:
            q = ratio_powered ** (1.0 / power)

        b1 = bm / (q ** (m - 1))
        return cls(b1=b1, q=q)

    @classmethod
    def from_seq(cls, seq: List[Union[int, float]]) -> "geom":
        """Ro'yxatdan progressiya yasash: geom.from_seq([2, 6, 18, 54])"""
        if len(seq) < 2:
            raise ValueError("Kamida 2 ta son kerak!")
        if any(x == 0 for x in seq):
            raise ValueError("Geometrik progressiya hadlarida 0 bo'lmasligi kerak!")

        q = seq[1] / seq[0]
        for i in range(2, len(seq)):
            if not math.isclose(seq[i] / seq[i - 1], q, rel_tol=1e-7, abs_tol=1e-7):
                raise ValueError("Ketma-ketlik geometrik progressiya emas!")

        return cls(b1=seq[0], q=q)

    def bn(self, n: int) -> float:
        """n-had: bn = b1 * q^(n - 1)"""
        if n < 1:
            raise ValueError("n kamida 1 bo'lishi kerak!")
        return self.b1 * (self.q ** (n - 1))

    def sn(self, n: int) -> float:
        """Dastlabki n ta had yig'indisi: Sn"""
        if n < 1:
            raise ValueError("n kamida 1 bo'lishi kerak!")
        if math.isclose(self.q, 1.0):
            return n * self.b1
        return self.b1 * (self.q ** n - 1) / (self.q - 1)

    def s(self, start: int, end: int) -> float:
        """start-haddan end-hadgacha yig'indi"""
        if start < 1 or end < 1 or start > end:
            raise ValueError("1 <= start <= end bo'lishi kerak!")
        count = end - start + 1
        b_start = self.bn(start)
        if math.isclose(self.q, 1.0):
            return count * b_start
        return b_start * (self.q ** count - 1) / (self.q - 1)

    def pn(self, n: int) -> float:
        """Dastlabki n ta had ko'paytmasi: Pn"""
        if n < 1:
            raise ValueError("n kamida 1 bo'lishi kerak!")
        exponent = n * (n - 1) / 2
        return (self.b1 ** n) * (self.q ** exponent)

    def sinf(self) -> float:
        """Cheksiz kamayuvchi progressiya yig'indisi (|q| < 1)"""
        if abs(self.q) >= 1.0:
            raise ValueError(f"Cheksiz yig'indi faqat |q| < 1 bo'lganda mavjud! q={self.q}")
        return self.b1 / (1 - self.q)

    def find(self, val: float) -> Optional[int]:
        """Qiymat nechanchi had (n) ekanligini topish"""
        if val == 0 or (self.b1 > 0 and self.q > 0 and val <= 0):
            return None
        
        if math.isclose(self.q, 1.0):
            return 1 if math.isclose(val, self.b1) else None

        ratio = val / self.b1
        if ratio <= 0 and self.q >= 0:
            return None

        try:
            if self.q > 0 and ratio > 0:
                n_minus_1 = math.log(ratio, self.q)
                n = n_minus_1 + 1
                if n >= 1 and math.isclose(n, round(n), rel_tol=1e-7, abs_tol=1e-7):
                    return int(round(n))
            else:
                for i in range(1, 100000):
                    term = self.bn(i)
                    if math.isclose(term, val, rel_tol=1e-7, abs_tol=1e-7):
                        return i
                    if abs(term) > abs(val) and abs(self.q) > 1:
                        break
        except (ValueError, ZeroDivisionError, OverflowError):
            pass

        return None

    def gen(self, n: int) -> List[float]:
        """Dastlabki n ta hadni ro'yxat qilib olish"""
        if n < 1:
            raise ValueError("n kamida 1 bo'lishi kerak!")
        return [self.bn(i) for i in range(1, n + 1)]

    def has(self, val: float) -> bool:
        """Qiymat progressiyada bormi?"""
        return self.find(val) is not None

    def __call__(self, n: int) -> float:
        """g(n) shaklida tezkor n-hadni olish"""
        return self.bn(n)

    def __getitem__(self, item):
        """g[n] yoki g[1:5] orqali hadlarni olish"""
        if isinstance(item, int):
            if item < 1:
                raise IndexError("Indeks 1 dan boshlanadi!")
            return self.bn(item)
        elif isinstance(item, slice):
            start = 1 if item.start is None else item.start
            stop = item.stop
            step = 1 if item.step is None else item.step
            if start < 1:
                raise IndexError("Start kamida 1 bo'lishi kerak!")
            if stop is None:
                raise ValueError("Stop berilishi shart!")
            return [self.bn(i) for i in range(start, stop, step)]
        raise TypeError("Indeks butun son yoki slice bo'lishi kerak!")

    def __repr__(self) -> str:
        return f"geom(b1={self.b1}, q={self.q})"

    def __str__(self) -> str:
        sample = ", ".join(str(self.bn(i)) for i in range(1, 5))
        return f"geom: [{sample}, ...]"


# Qisqa tezkor funksiyalar
def bn(b1: float, q: float, n: int) -> float:
    """Geometrik n-had: bn(b1, q, n)"""
    return geom(b1, q).bn(n)


def sn_geom(b1: float, q: float, n: int) -> float:
    """Geometrik n ta yig'indisi"""
    return geom(b1, q).sn(n)


def sinf(b1: float, q: float) -> float:
    """Cheksiz kamayuvchi progressiya yig'indisi"""
    return geom(b1, q).sinf()


def pn(b1: float, q: float, n: int) -> float:
    """Geometrik n ta had ko'paytmasi"""
    return geom(b1, q).pn(n)


# Aliaslar
Geom = geom
GeometricProgression = geom
