from progressions import arif, geom, detect

# 1. Arifmetik progressiya: a1=2, d=3 (2, 5, 8, 11, 14, ...)
p = arif(2, 3)
print("5-had:", p(5))          # 14.0
print("10 ta yig'indi:", p.sn(10)) # 155.0

# 2. Geometrik progressiya: b1=3, q=2 (3, 6, 12, 24, 48, ...)
g = geom(3, 2)
print("5-had:", g(5))          # 48.0
print("5 ta yig'indi:", g.sn(5))  # 93.0

# 3. Ketma-ketlikdan aniqlash
aniqlangan = detect([5, 10, 15, 20])
print("Aniqlangan:", aniqlangan) # arif(a1=5.0, d=5.0)