import pandas as pd

df = pd.read_csv("dados/bola.csv")
v = df[(df["deteccao"] == 1) & (df["bola_vista_real"] == 1)].copy()
v["largura"] = v["x_max"] - v["x_min"]
v["altura"] = v["y_max"] - v["y_min"]
v["razao"] = v["largura"] / v["altura"]
v["x_centro"] = (v["x_min"] + v["x_max"]) / 2
v["y_centro"] = (v["y_min"] + v["y_max"]) / 2

# Largura que a geometria esperaria para a distancia real (usa a mesma formula, ao contrario)
import math
F = 320 / math.tan(math.radians(35))
v["reta_real"] = (v["distancia_real"] ** 2 + 0.44 ** 2) ** 0.5
v["largura_esperada"] = F * 0.14 / v["reta_real"]
v["excesso"] = v["largura"] / v["largura_esperada"]

print("Quadros com caixa >1.5x maior que o esperado:")
sus = v[v["excesso"] > 1.5]
print(len(sus), "quadros")
print(sus.groupby("episodio")["t"].agg(["min", "max", "count"]))
print()
print("Razao largura/altura: normais x suspeitos")
print("normais :", round(v[v["excesso"] <= 1.5]["razao"].mean(), 2))
print("suspeitos:", round(sus["razao"].mean(), 2))
print()
print("Exemplos de suspeitos:")
print(sus[["episodio", "t", "largura", "altura", "x_centro", "y_centro", "distancia_real"]].head(8).to_string())