<div align="center">

# ⚡ progressions_uz (progressions-py)

### Arifmetik va geometrik progressiyalarni hisoblash, tahlil qilish va aniqlash uchun zamonaviy Python kutubxonasi.

[![PyPI Version](https://img.shields.io/pypi/v/progressions-uz.svg?color=blue&style=for-the-badge&logo=pypi&logoColor=white)](https://pypi.org/project/progressions-uz/)
[![Python Versions](https://img.shields.io/pypi/pyversions/progressions-uz.svg?style=for-the-badge&logo=python&logoColor=white)](https://pypi.org/project/progressions-uz/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![VS Code](https://img.shields.io/badge/IDE-VS%20Code-007ACC.svg?style=for-the-badge&logo=visual-studio-code&logoColor=white)](https://code.visualstudio.com/)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Repo-181717.svg?style=for-the-badge&logo=github&logoColor=white)](https://github.com/maruf-programmer/postgress-kutubxona)

<br/>

[📦 PyPI Sahifasi](https://pypi.org/project/progressions-uz/) • [📖 Hujjatlar](#-mundarija) • [🚀 O'rnatish](#-ornatish-installation) • [💡 Namunalar](#-ishlatish-qollanmasi) • [👨‍💻 Muallif](#-muallif)

</div>

---

## 📌 Mundarija

- [Imkoniyatlari](#-asosiy-imkoniyatlar)
- [O'rnatish](#-ornatish-installation)
- [Qisqa va Oson Sintaksis](#-qisqa-va-oson-sintaksis)
- [Ishlatish Qo'llanmasi](#-ishlatish-qollanmasi)
  - [1. Arifmetik Progressiya (`arif`)](#1-arifmetik-progressiya-arif)
  - [2. Geometrik Progressiya (`geom`)](#2-geometrik-progressiya-geom)
  - [3. Bitta Qatorli Tezkor Funksiyalar](#3-bitta-qatorli-tezkor-funksiyalar)
  - [4. Ketma-ketlikdan Avtomatik Aniqlash (`detect`)](#4-ketma-ketlikdan-avtomatik-aniqlash-detect)
- [Formulalar Jamg'armasi](#-formulalar-jadvali)
- [Muallif](#-muallif)
- [Litsenziya](#-litsenziya)

---

## ✨ Asosiy Imkoniyatlar

- 🚀 **Ultra-qisqa sintaksis:** `arif`, `geom`, `detect` orqali bir necha harfda yozish.
- 🎯 **To'g'ridan-to'g'ri chaqirish (Callable & Slicing):** `p(5)` yoki `p[5]` orqali $n$-hadni olish, `p[1:5]` orqali oraliqni kesib olish.
- 🧮 **Barcha formulalar qamrovi:** Hadlar, yig'indilar, ko'paytmalar, cheksiz progressiya yig'indisi.
- 🔍 **Smart Detector:** Ixtiyoriy ketma-ketlik berilganda qaysi progressiya ekanligini avtomatik topadi.
- ⚡ **Nol qaramlik (Zero-dependency):** Faqat Python standart kutubxonalarida ishlaydi, ortiqcha yuklama yo'q.

---

## 📥 O'rnatish (Installation)

PyPI rasmiy omboridan `pip` orqali bir qatorda o'rnatiladi:

```bash
pip install progressions-uz
```

Yoki oxirgi versiyaga yangilash:
```bash
pip install --upgrade progressions-uz
```

---

## ⚡ Qisqa va Oson Sintaksis

| Vazifasi | Qisqa Sintaksis | Misol |
| :--- | :--- | :--- |
| **Arifmetik yaratish** | `arif(a1, d)` | `p = arif(2, 3)` |
| **Geometrik yaratish** | `geom(b1, q)` | `g = geom(3, 2)` |
| **$n$-hadni olish** | `p(n)` yoki `p[n]` | `p(5)` $\rightarrow$ `14.0` |
| **$n$ ta had yig'indisi** | `p.sn(n)` | `p.sn(10)` $\rightarrow$ `155.0` |
| **Oraliq yig'indisi** | `p.s(start, end)` | `p.s(2, 6)` $\rightarrow$ `55.0` |
| **Hadlar ko'paytmasi** | `g.pn(n)` | `g.pn(4)` $\rightarrow$ `5184.0` |
| **Cheksiz yig'indi** | `g.sinf()` | `g.sinf()` $\rightarrow$ `8.0` |
| **Soni nechanchi hadligi**| `p.find(val)` | `p.find(17)` $\rightarrow$ `6` |
| **Avtomatik aniqlash** | `detect(list)` | `detect([5, 10, 15])` |

---

## 💻 Ishlatish Qo'llanmasi

Kutubxonani import qilish:
```python
from progressions import arif, geom, detect, an, sn, bn, sinf, pn
```

### 1. Arifmetik Progressiya (`arif`)

$a_1 = 2$ va ayirmasi $d = 3$ bo'lgan ketma-ketlik ($2, 5, 8, 11, 14, 17, \dots$):

```python
from progressions import arif

# Progressiya e'lon qilish
p = arif(a1=2, d=3)

# 1. n-hadni olish
print(p(5))        # 14.0 (to'g'ridan-to'g'ri funksiya kabi chaqirish)
print(p[5])        # 14.0 (indeks orqali)
print(p.an(5))     # 14.0

# 2. Yig'indilar
print(p.sn(10))    # 155.0 (dastlabki 10 ta had yig'indisi: S10)
print(p.s(2, 6))   # 55.0 (2-haddan 6-hadgacha bo'lgan yig'indi)

# 3. Qidirish va tekshirish
print(p.find(17))  # 6 (17 soni 6-had ekanligini bildiradi)
print(p.has(17))   # True
print(p.has(18))   # False

# 4. Hadlar ro'yxatini generatsiya qilish
print(p.gen(5))    # [2.0, 5.0, 8.0, 11.0, 14.0]
print(p[1:4])      # [2.0, 5.0, 8.0] (slicing)

# 5. Ikkita had orqali avtomatik aniqlash (a3=9 va a7=21 bo'lsa)
p_custom = arif.from_terms(m=3, am=9, k=7, ak=21)
print(p_custom)    # arif(a1=3.0, d=3.0)

# 6. Ro'yxatdan hosil qilish
p_seq = arif.from_seq([5, 8, 11, 14, 17])
```

---

### 2. Geometrik Progressiya (`geom`)

$b_1 = 3$ va maxraji $q = 2$ bo'lgan ketma-ketlik ($3, 6, 12, 24, 48, 96, \dots$):

```python
from progressions import geom

# Progressiya e'lon qilish
g = geom(b1=3, q=2)

# 1. n-hadni olish
print(g(5))        # 48.0
print(g[5])        # 48.0
print(g.bn(5))     # 48.0

# 2. Yig'indi va ko'paytma
print(g.sn(5))     # 93.0 (dastlabki 5 ta had yig'indisi: S5)
print(g.pn(4))     # 5184.0 (dastlabki 4 ta had ko'paytmasi: P4)

# 3. Soni nechanchi hadligi
print(g.find(96))  # 6 (96 soni 6-had)

# 4. Cheksiz kamayuvchi geometrik progressiya (|q| < 1)
g_inf = geom(b1=4, q=0.5)
print(g_inf.sinf()) # 8.0 (S_inf = b1 / (1 - q))

# 5. Ikkita had orqali topish (b2=6 va b4=24 bo'lsa)
g_custom = geom.from_terms(m=2, bm=6, k=4, bk=24)
print(g_custom)    # geom(b1=3.0, q=2.0)
```

---

### 3. Bitta Qatorli Tezkor Funksiyalar

Sinf yaratmasdan darhol hisob-kitob qilish uchun:

```python
from progressions import an, sn, bn, sinf, pn

print(an(a1=2, d=3, n=5))      # 14.0 (arifmetik 5-had)
print(sn(a1=1, d=1, n=10))     # 55.0 (1 dan 10 gacha sonlar yig'indisi)
print(bn(b1=3, q=2, n=5))      # 48.0 (geometrik 5-had)
print(pn(b1=2, q=3, n=3))      # 216.0 (2 * 6 * 18)
print(sinf(b1=4, q=0.5))       # 8.0 (cheksiz kamayuvchi yig'indi)
```

---

### 4. Ketma-ketlikdan Avtomatik Aniqlash (`detect`)

Berilgan sonlar ro'yxatining turini va parametrlarini avtomatik aniqlaydi:

```python
from progressions import detect

# 1. Arifmetik ketma-ketlik
res1 = detect([5, 10, 15, 20, 25])
print(type(res1).__name__)  # arif
print(res1.a1, res1.d)      # a1=5.0, d=5.0

# 2. Geometrik ketma-ketlik
res2 = detect([2, 6, 18, 54])
print(type(res2).__name__)  # geom
print(res2.b1, res2.q)      # b1=2.0, q=3.0
```

---

## 📐 Formulalar Jadvali

| Tushuncha | Arifmetik Progressiya | Geometrik Progressiya |
| :--- | :--- | :--- |
| **$n$-had formulasi** | $a_n = a_1 + (n - 1)d$ | $b_n = b_1 \cdot q^{n-1}$ |
| **$n$ ta had yig'indisi** | $S_n = \frac{n(a_1 + a_n)}{2} = \frac{n(2a_1 + (n-1)d)}{2}$ | $S_n = \frac{b_1(q^n - 1)}{q - 1} \quad (q \neq 1)$ |
| **Hadlar ko'paytmasi** | — | $P_n = b_1^n \cdot q^{\frac{n(n-1)}{2}}$ |
| **Cheksiz yig'indi** | — | $S_\infty = \frac{b_1}{1 - q} \quad (\|q\| < 1)$ |
| **Ayirma / Maxraj** | $d = \frac{a_k - a_m}{k - m}$ | $q^{k-m} = \frac{b_k}{b_m}$ |

---

## 👨‍💻 Muallif

- **Muallif:** Maruf Amonturdiyev
- **GitHub:** [@maruf-programmer](https://github.com/maruf-programmer)
- **PyPI:** [progressions-uz](https://pypi.org/project/progressions-uz/)

---

## 📄 Litsenziya

Ushbu loyiha [MIT License](LICENSE) asosida tarqatiladi.
