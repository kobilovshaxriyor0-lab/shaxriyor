"""Savdo rejasi va faktini hisoblaydi.
Ishlatish: python hisobla.py namuna.xlsx --jami 27 --otgan 21
"""
import argparse
import pandas as pd

p = argparse.ArgumentParser()
p.add_argument("fayl")
p.add_argument("--jami", type=int, required=True, help="oydagi ish kunlari")
p.add_argument("--otgan", type=int, required=True, help="o'tgan ish kunlari")
a = p.parse_args()
if not 0 < a.otgan <= a.jami:
    p.error("--otgan 1 dan --jami gacha bo'lishi kerak")

df = pd.read_excel(a.fayl)
kerakli = {"Hudud", "Reja", "Fakt"}
if not kerakli <= set(df.columns):
    p.error(f"Faylda ustunlar bo'lishi kerak: {', '.join(sorted(kerakli))}")
if (df["Reja"] <= 0).any() or df[["Reja", "Fakt"]].isna().any().any():
    p.error("Reja 0 dan katta, Fakt esa bo'sh bo'lmasligi kerak")

qolgan = a.jami - a.otgan
df["Fakt %"] = (df["Fakt"] / df["Reja"] * 100).round(1)
df["Prognoz"] = (df["Fakt"] / a.otgan * a.jami).round()
df["Prognoz %"] = (df["Prognoz"] / df["Reja"] * 100).round(1)
farq = (df["Reja"] - df["Fakt"]).clip(lower=0)
df["Kuniga kerak"] = (farq / qolgan).round() if qolgan else farq

df = df.sort_values("Prognoz %", ascending=False)
df.to_excel("hisobot.xlsx", index=False)
print(df.to_string(index=False))
