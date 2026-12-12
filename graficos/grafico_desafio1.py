import math
import sys
import pandas as pd
import matplotlib.pyplot as plt

sys.path.insert(0, "modelos")
from desafio1_bola import InterpretadorBola

df = pd.read_csv("dados/bola.csv")
linhas = []
for ep, g in df.groupby("episodio"):
    interp = InterpretadorBola()  # reinicia a cada episodio
    for r in g.itertuples():
        s = interp.processar(r.t, r.deteccao, r.x_min, r.y_min, r.x_max, r.y_max)
        if r.bola_vista_real == 1 and s["distancia_m"] is not None:
            linhas.append((r.distancia_real, abs(s["distancia_m"] - r.distancia_real)))

res = pd.DataFrame(linhas, columns=["dist_real", "erro"])
print("Erro medio:", round(res["erro"].mean(), 3), "m")
print("Erro maximo:", round(res["erro"].max(), 3), "m")
print(res.groupby(pd.cut(res["dist_real"], [0, 0.5, 1, 1.5, 2, 3, 4]), observed=True)["erro"].agg(["mean", "max", "count"]))

plt.scatter(res["dist_real"], res["erro"], s=4)
plt.xlabel("Distancia real (m)")
plt.ylabel("Erro absoluto da distancia (m)")
plt.title("Desafio 1: erro x distancia real")
plt.savefig("graficos/desafio1_erro_distancia.png", dpi=120)
print("Grafico salvo.")