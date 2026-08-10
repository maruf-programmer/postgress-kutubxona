"""
Qisqa va oson sintaksis namunasi (arif, geom, detect).
"""

from src.progressions import arif, geom, detect, an, sn, bn, sinf


def main():
    print("=" * 50)
    print("      QISQA VA OSON PROGRESSIYA KUTUBXONASI")
    print("=" * 50)

    # 1. Arifmetik (arif)
    print("\n1. Arifmetik progressiya: a1=2, d=3 (2, 5, 8, 11, ...)")
    p = arif(2, 3)
    print(f"5-had: p(5)   = {p(5)}")
    print(f"5-had: p[5]   = {p[5]}")
    print(f"10 ta yig'indi: p.sn(10) = {p.sn(10)}")
    print(f"2..6 hadlar yig'indisi:  = {p.s(2, 6)}")
    print(f"17 soni indeksi: p.find(17) = {p.find(17)}")
    print(f"Dastlabki 6 ta had: p.gen(6) = {p.gen(6)}")

    # 2. Geometrik (geom)
    print("\n2. Geometrik progressiya: b1=3, q=2 (3, 6, 12, 24, ...)")
    g = geom(3, 2)
    print(f"5-had: g(5)   = {g(5)}")
    print(f"5-had: g[5]   = {g[5]}")
    print(f"5 ta yig'indi: g.sn(5) = {g.sn(5)}")
    print(f"4 ta ko'paytma: g.pn(4)= {g.pn(4)}")
    print(f"96 soni indeksi: g.find(96) = {g.find(96)}")

    # 3. Cheksiz kamayuvchi geometrik progressiya
    print("\n3. Cheksiz kamayuvchi: b1=4, q=0.5")
    g_inf = geom(4, 0.5)
    print(f"Cheksiz yig'indi: g.sinf() = {g_inf.sinf()}")

    # 4. Qisqa alohida funksiyalar
    print("\n4. Bitta qatorli qisqa funksiyalar:")
    print(f"an(2, 3, 5) -> {an(2, 3, 5)}")
    print(f"sn(1, 1, 10)-> {sn(1, 1, 10)}")
    print(f"bn(3, 2, 5) -> {bn(3, 2, 5)}")
    print(f"sinf(4, 0.5)-> {sinf(4, 0.5)}")

    # 5. Avtomatik aniqlash (detect)
    print("\n5. Ketma-ketlikni aniqlash:")
    res1 = detect([5, 10, 15, 20])
    print(f"[5, 10, 15, 20] -> {res1} (a1={res1.a1}, d={res1.d})")

    res2 = detect([2, 6, 18, 54])
    print(f"[2, 6, 18, 54]  -> {res2} (b1={res2.b1}, q={res2.q})")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
