import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("dados/queda.csv")

# 1) Localiza cada queda (trecho continuo com rotulo diferente de em_pe)
quedas = []
for ep, g in df.groupby("episodio"):
    g = g.reset_index(drop=True)
    bloco = (g["rotulo_real"] != g["rotulo_real"].shift()).cumsum()
    for _, x in g.groupby(bloco):
        if x["rotulo_real"].iloc[0] != "em_pe":
            quedas.append((ep, x["rotulo_real"].iloc[0], x["t"].iloc[0], x["t"].iloc[-1]))

# 2) Tabela: o que cada sensor faz no inicio de cada queda
print(f"{'ep':>3} {'rotulo':<14}{'inicio':>8}{'fim':>8}{'ax mediano':>12}{'gy soma(-0,6..+0,1s)':>22}")
for ep, rot, t0, t1 in quedas:
    g = df[df["episodio"] == ep]
    dentro = g[(g["t"] >= t0) & (g["t"] <= t1)]
    antes = g[(g["t"] >= t0 - 0.6) & (g["t"] < t0 + 0.1)]
    print(f"{ep:>3} {rot:<14}{t0:>8.2f}{t1:>8.2f}{dentro['ax'].median():>12.2f}{antes['gy'].sum():>22.1f}")

# 3) Grafico: ax, az e gy ao redor de cada queda
fig, eixos = plt.subplots(len(quedas), 1, figsize=(9, 2.6 * len(quedas)), sharex=False)
for eixo, (ep, rot, t0, t1) in zip(eixos, quedas):
    g = df[(df["episodio"] == ep) & (df["t"] >= t0 - 3) & (df["t"] <= t1 + 2)]
    eixo.plot(g["t"], g["ax"], label="ax")
    eixo.plot(g["t"], g["az"], label="az")
    eixo.plot(g["t"], g["gy"] * 3, label="gy x3")
    eixo.axvspan(t0, t1, alpha=0.15, color="red")
    eixo.set_title(f"Episodio {ep}: {rot} (faixa vermelha = rotulo real)", fontsize=9)
    eixo.legend(loc="upper left", fontsize=7, ncol=3)
plt.tight_layout()
plt.savefig("graficos/explorar_queda.png", dpi=110)
print("\nGrafico salvo em graficos/explorar_queda.png")