import sys
import pandas as pd
import matplotlib.pyplot as plt

sys.path.insert(0, "modelos")
import desafio1_bola as m

df = pd.read_csv("dados/bola.csv")
esperas = [0, 1, 2, 3, 5, 8, 10, 15, 20, 30, 40]
res = []

print(f"{'espera':>7}{'vista':>8}{'lado':>8}{'perto':>8}{'erro(m)':>9}")
for espera in esperas:
    m.ESPERA = espera
    vista = lado = perto = tot = vis = 0
    erros = []
    for ep, g in df.groupby("episodio"):
        it = m.InterpretadorBola()  # reinicia a cada episodio
        for r in g.itertuples():
            s = it.processar(r.t, r.deteccao, r.x_min, r.y_min, r.x_max, r.y_max)
            tot += 1
            vista += (s["bola_vista"] == bool(r.bola_vista_real))
            if r.bola_vista_real == 1:
                vis += 1
                lado += (s["lado"] == r.lado_real)
                perto += (s["perto"] == bool(r.perto_real))
                if s["distancia_m"] is not None:
                    erros.append(abs(s["distancia_m"] - r.distancia_real))
    erro = sum(erros) / len(erros)
    res.append((espera, 100 * vista / tot, 100 * lado / vis, 100 * perto / vis, erro))
    print(f"{espera:>7}{res[-1][1]:>7.1f}%{res[-1][2]:>7.1f}%{res[-1][3]:>7.1f}%{erro:>9.3f}")

plt.plot([r[0] for r in res], [r[1] for r in res], marker="o", label="bola_vista")
plt.plot([r[0] for r in res], [r[2] for r in res], marker="s", label="lado")
plt.plot([r[0] for r in res], [r[3] for r in res], marker="^", label="perto")
plt.xlabel("Espera sem deteccao (quadros)")
plt.ylabel("Acerto (%)")
plt.title("Desafio 1: efeito do tempo de espera")
plt.legend()
plt.savefig("graficos/desafio1_espera.png", dpi=120)
print("Grafico salvo.")