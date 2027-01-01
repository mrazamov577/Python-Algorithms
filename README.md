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

## Tartibsiz ro‘yxatda qidirish

[Merge sort](merge_sort.py) ro‘yxatni ikkiga bo‘ladi, har bir yarmini saralaydi va ularni birlashtiradi. Masalan, `[8, 3]` va `[-1, 3]` saralangach, `[3, 8]` va `[-1, 3]` hosil bo‘ladi. Har qadamda ikki ro‘yxatning hali olinmagan birinchi sonlari solishtiriladi. Teng bo‘lsa, chapdagisi avval olinadi.

```python
from merge_sort import merge_sort
from binary_search import search_range

numbers = [8, 3, -1, 3]
ordered = merge_sort(numbers)
print(ordered)                    # [-1, 3, 3, 8]
print(search_range(ordered, 3))   # (1, 2)
print(numbers)                    # [8, 3, -1, 3]
```

**Indekslar saralangan nusxaga tegishli.** Dastlabki ro‘yxatda 3 soni 1 va 3-indekslarda turgan edi.

Bir marta qidirish uchun oddiy ketma-ket qidiruv O(n) vaqt oladi. Ko‘p marta qidirishda nusxani bir marta O(n log n) vaqtda saralab, har bir keyingi qidiruvni O(log n) vaqtda bajarish mumkin. Saralash uchun O(n) qo‘shimcha xotira kerak.

## Tekshirish

Python 3.9 yoki yangiroq versiyada loyiha papkasidan ishga tushiring. Qo‘shimcha kutubxona kerak emas.

```powershell
python -m unittest -v test_binary_search test_merge_sort
python -m doctest binary_search.py merge_sort.py
```

[Testlar](test_binary_search.py) uchala funksiya natijasini oddiy ketma-ket qidiruv bilan solishtiradi. Birinchi test 9 009 holatni, ikkinchisi katta butun sonlar va ketma-ket 4 096 ta nol qatnashgan yana 5 holatni tekshiradi.

[Saralash testlari](test_merge_sort.py) −1, 0 va 1 sonlaridan tuzilgan 0 dan 7 tagacha elementli barcha 3 280 ro‘yxatni Python’dagi `sorted` natijasi bilan solishtiradi. Alohida testlar teng qiymatlarning tartibini, kamayish tartibidagi 4 097 ta sonni va saralashdan keyingi qidiruvni tekshiradi.
