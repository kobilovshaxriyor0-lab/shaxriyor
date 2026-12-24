# Savdo reja-fakt hisoblagichi

Hududlar bo'yicha rejaning bajarilishi, oy oxiri prognozi va rejaga yetish uchun kunlik kerakli hajmni hisoblaydi.

## Ishga tushirish

```bash
pip install pandas openpyxl
python hisobla.py namuna.xlsx --jami 27 --otgan 21
```

## Kirish fayli

Excel fayl, birinchi varaqda ustunlar: `Hudud`, `Reja`, `Fakt`.

## Natija

`hisobot.xlsx` fayli, hududlar prognoz foizi bo'yicha tartiblangan.

- Prognoz = Fakt / o'tgan kunlar × jami kunlar
- Kuniga kerak = (Reja − Fakt) / qolgan kunlar

`namuna.xlsx` dagi barcha ma'lumotlar o'ylab topilgan.
