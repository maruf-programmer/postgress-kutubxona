from typing import List, Union, Iterator, Optional
import math


class arif:
    """
    Arifmetik progressiya (qisqa nom: arif).
    
    Misol:
        p = arif(a1=2, d=3)  # 2, 5, 8, 11, ...
        p(5)   # 5-had -> 14
        p[5]   # 5-had -> 14
        p.sn(10) # 10 ta had yig'indisi -> 155
    """

    def __init__(self, a1: float, d: float):
        self.a1 = float(a1)
        self.d = float(d)

    @classmethod
    def from_terms(cls, m: int, am: float, k: int, ak: float) -> "arif":
        """Ikkita haddan progressiyani topish: arif.from_terms(3, 9, 7, 21)"""
        if m == k:
            raise ValueError("m va k bir xil bo'lishi mumkin emas!")
        if m < 1 or k < 1:
            raise ValueError("Had indeksi kamida 1 bo'lishi kerak!")

        d = (ak - am) / (k - m)
        a1 = am - (m - 1) * d
        return cls(a1=a1, d=d)

    @classmethod
    def from_seq(cls, seq: List[Union[int, float]]) -> "arif":
        """Ro'yxatdan progressiya yasash: arif.from_seq([2, 5, 8, 11])"""
        if len(seq) < 2:
            raise ValueError("Kamida 2 ta son kerak!")

        d = seq[1] - seq[0]
        for i in range(2, len(seq)):
            if not math.isclose(seq[i] - seq[i - 1], d, rel_tol=1e-9, abs_tol=1e-9):
                raise ValueError("Ketma-ketlik arifmetik progressiya emas!")

        return cls(a1=seq[0], d=d)

    def an(self, n: int) -> float:
        """n-had: an = a1 + (n - 1) * d"""
        if n < 1:
            raise ValueError("n kamida 1 bo'lishi kerak!")
        return self.a1 + (n - 1) * self.d

    def sn(self, n: int) -> float:
        """Dastlabki n ta had yig'indisi: Sn"""
        if n < 1:
            raise ValueError("n kamida 1 bo'lishi kerak!")
        return n * (2 * self.a1 + (n - 1) * self.d) / 2

    def s(self, start: int, end: int) -> float:
        """start-haddan end-hadgacha yig'indi"""
        if start < 1 or end < 1 or start > end:
            raise ValueError("1 <= start <= end bo'lishi kerak!")
        count = end - start + 1
        return count * (self.an(start) + self.an(end)) / 2

    def find(self, val: float) -> Optional[int]:
        """Qiymat nechanchi had (n) ekanligini topish"""
        if self.d == 0:
            return 1 if math.isclose(val, self.a1) else None
        n = (val - self.a1) / self.d + 1
        if n >= 1 and math.isclose(n, round(n), rel_tol=1e-9, abs_tol=1e-9):
            return int(round(n))
        return None

    def gen(self, n: int) -> List[float]:
        """Dastlabki n ta hadni ro'yxat qilib olish"""
        if n < 1:
            raise ValueError("n kamida 1 bo'lishi kerak!")
        return [self.an(i) for i in range(1, n + 1)]

    def has(self, val: float) -> bool:
        """Qiymat progressiyada bormi?"""
        return self.find(val) is not None

    def __call__(self, n: int) -> float:
        """p(n) shaklida tezkor n-hadni olish"""
        return self.an(n)

    def __getitem__(self, item):
        """p[n] yoki p[1:5] orqali hadlarni olish"""
        if isinstance(item, int):
            if item < 1:
                raise IndexError("Indeks 1 dan boshlanadi!")
            return self.an(item)
        elif isinstance(item, slice):
            start = 1 if item.start is None else item.start
            stop = item.stop
            step = 1 if item.step is None else item.step
            if start < 1:
                raise IndexError("Start kamida 1 bo'lishi kerak!")
            if stop is None:
                raise ValueError("Stop berilishi shart!")
            return [self.an(i) for i in range(start, stop, step)]
        raise TypeError("Indeks butun son yoki slice bo'lishi kerak!")

    def __repr__(self) -> str:
        return f"arif(a1={self.a1}, d={self.d})"

    def __str__(self) -> str:
        sample = ", ".join(str(self.an(i)) for i in range(1, 5))
        return f"arif: [{sample}, ...]"


# Qisqa tezkor funksiyalar
def an(a1: float, d: float, n: int) -> float:
    """Arifmetik n-had: an(a1, d, n)"""
    return arif(a1, d).an(n)


def sn(a1: float, d: float, n: int) -> float:
    """Arifmetik n ta yig'indisi: sn(a1, d, n)"""
    return arif(a1, d).sn(n)


# Aliaslar
Arif = arif
ArithmeticProgression = arif
