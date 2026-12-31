# Python-Algorithms

## Ikkilik qidiruv

[Uchta funksiya](binary_search.py) o‘sish tartibida saralangan butun sonlar ro‘yxati bilan ishlaydi. Indekslar 0 dan boshlanadi.

```python
from binary_search import binary_search, search_range, count_occurrences

numbers = [-4, 2, 2, 2, 9]
print(binary_search(numbers, 2))       # 1
print(search_range(numbers, 2))        # (1, 3)
print(count_occurrences(numbers, 2))   # 3
```

Agar 2 o‘rniga 7 ni qidirsangiz, natijalar mos ravishda `-1`, `(-1, -1)` va `0` bo‘ladi.

### Nega 3 − 1 + 1?

Birinchi qidiruv 2 sonining eng chap indeksini topadi. Ikkinchi qidiruv 2 dan katta birinchi qiymatning indeksini topadi. Bu misolda u 4, demak oxirgi mos indeks 3. Ikkala chegara ham hisobga kirgani uchun takrorlanish soni `3 - 1 + 1 = 3`.

Har bir funksiya O(log n) vaqtda ishlaydi va O(1) qo‘shimcha xotira talab qiladi. Saralash bu hisobga kirmaydi.

### Tekshirish

Python 3.9 yoki yangiroq versiyada loyiha papkasidan ishga tushiring. Qo‘shimcha kutubxona kerak emas.

```powershell
python -m unittest -v test_binary_search
python -m doctest binary_search.py
```

[Testlar](test_binary_search.py) uchala funksiya natijasini oddiy ketma-ket qidiruv bilan solishtiradi. Birinchi test 9 009 holatni, ikkinchisi katta butun sonlar va ketma-ket 4 096 ta nol qatnashgan yana 5 holatni tekshiradi.
