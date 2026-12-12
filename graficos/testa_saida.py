import sys
import pandas as pd
import matplotlib.pyplot as plt

sys.path.insert(0, "modelos")
import desafio2_queda as m

df = pd.read_csv("dados/queda.csv")
COLS = ["t", "ax", "ay", "az", "gx", "gy", "gz"]
JANELA_ANTES = 1.0
saidas = [60, 45, 30, 20, 15, 10, 5]

print(f"{'saida':>6}{'acerto':>8}{'detect.':>9}{'atraso':>9}{'alarmes':>9}")
res = []
for s in saidas:
    m.LIMITE_SAIDA = s
    certos = total = detect = nq = alarmes = 0
    atrasos = []
    for ep, g in df.groupby("episodio"):
        g = g.reset_index(drop=True)
        it = m.InterpretadorQueda()
        g["pred"] = [it.processar(*r) for r in g[COLS].itertuples(index=False)]
        certos += (g["pred"] == g["rotulo_real"]).sum()
        total += len(g)
        bloco = (g["rotulo_real"] != g["rotulo_real"].shift()).cumsum()
        janelas = []
        for _, x in g.groupby(bloco):
            if x["rotulo_real"].iloc[0] == "em_pe":
                continue
            t0, t1 = x["t"].iloc[0], x["t"].iloc[-1]
            janelas.append((t0 - JANELA_ANTES, t1))
            nq += 1
            w = g[(g["t"] >= t0 - JANELA_ANTES) & (g["t"] <= t1) & (g["pred"] != "em_pe")]
            if len(w):
                detect += 1
                atrasos.append(w["t"].iloc[0] - t0)
        run = (g["pred"] != g["pred"].shift()).cumsum()
        for _, x in g.groupby(run):
            if x["pred"].iloc[0] == "em_pe":
                continue
            a, b = x["t"].iloc[0], x["t"].iloc[-1]
            if not any(a <= j1 and b >= j0 for j0, j1 in janelas):
                alarmes += 1
    ac = 100 * certos / total
    res.append((s, ac))
    print(f"{s:>6}{ac:>7.1f}%{detect:>5}/{nq:<3}{sum(atrasos)/len(atrasos):>+8.2f}s{alarmes:>9}")

plt.plot([r[0] for r in res], [r[1] for r in res], marker="o")
plt.xlabel("Limite de saida da queda (graus)")
plt.ylabel("Acerto por leitura (%)")
plt.title("Desafio 2: efeito do limite de saida")
plt.savefig("graficos/desafio2_saida.png", dpi=120)
print("Grafico salvo.")