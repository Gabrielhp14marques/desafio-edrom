import sys
import numpy as np
import pandas as pd

sys.path.insert(0, "modelos")
import desafio2_queda as m

df0 = pd.read_csv("dados/queda.csv")
COLS = ["t", "ax", "ay", "az", "gx", "gy", "gz"]
JANELA_ANTES = 1.0


def janelas_de_queda(g):
    bloco = (g["rotulo_real"] != g["rotulo_real"].shift()).cumsum()
    return [(x["t"].iloc[0], x["t"].iloc[-1], x["rotulo_real"].iloc[0])
            for _, x in g.groupby(bloco) if x["rotulo_real"].iloc[0] != "em_pe"]


def avaliar(passo=1, ruido=0.0, semente=0):
    """passo: usa 1 de cada 'passo' leituras (2 = 25 Hz, 5 = 10 Hz). ruido: desvio padrao somado a ax, ay, az."""
    rng = np.random.default_rng(semente)
    certos = total = detectadas = nq = alarmes = 0
    atrasos = []
    for ep, g in df0.groupby("episodio"):
        g = g.iloc[::passo].reset_index(drop=True).copy()
        if ruido > 0:
            for c in ["ax", "ay", "az"]:
                g[c] = g[c] + rng.normal(0, ruido, len(g))
        it = m.InterpretadorQueda()
        g["pred"] = [it.processar(*r) for r in g[COLS].itertuples(index=False)]
        certos += (g["pred"] == g["rotulo_real"]).sum()
        total += len(g)
        jan = []
        for t0, t1, rot in janelas_de_queda(g):
            jan.append((t0 - JANELA_ANTES, t1))
            nq += 1
            w = g[(g["t"] >= t0 - JANELA_ANTES) & (g["t"] <= t1) & (g["pred"] != "em_pe")]
            if len(w):
                detectadas += 1
                atrasos.append(w["t"].iloc[0] - t0)
        run = (g["pred"] != g["pred"].shift()).cumsum()
        for _, x in g.groupby(run):
            if x["pred"].iloc[0] == "em_pe":
                continue
            a, b = x["t"].iloc[0], x["t"].iloc[-1]
            if not any(a <= j1 and b >= j0 for j0, j1 in jan):
                alarmes += 1
    atraso = sum(atrasos) / len(atrasos) if atrasos else float("nan")
    return 100 * certos / total, detectadas, nq, atraso, alarmes


# --- Margem: quanto o angulo chega perto de 60 graus com o robo em pe, andando? ---
ang = np.degrees(np.arctan2(-df0["ax"], df0["az"]))
seguro = pd.Series(True, index=df0.index)
for ep, g in df0.groupby("episodio"):
    for t0, t1, _ in janelas_de_queda(g):
        seguro[g.index[(g["t"] >= t0 - 1.5) & (g["t"] <= t1 + 1.5)]] = False
print(f"Margem: com o robo em pe (a mais de 1,5 s de qualquer queda), |angulo| maximo = {ang[seguro].abs().max():.1f} graus (limite de entrada: {m.LIMITE_ANGULO:.0f})")

# --- 1) Taxa de amostragem ---
print("\n1) TAXA DE AMOSTRAGEM (persistencia = %.2f s)" % m.PERSISTENCIA)
print(f"{'taxa':>8}{'acerto':>8}{'detect.':>9}{'atraso':>9}{'alarmes':>9}")
for passo, hz in [(1, 50), (2, 25), (5, 10)]:
    ac, det, nq, atr, al = avaliar(passo=passo)
    print(f"{hz:>6} Hz{ac:>7.1f}%{det:>5}/{nq:<3}{atr:>+8.2f}s{al:>9}")

# --- 2) Ruido ---
print("\n2) RUIDO (media de 5 repeticoes; persistencia = %.2f s)" % m.PERSISTENCIA)
print(f"{'ruido':>8}{'acerto':>8}{'detect.':>9}{'atraso':>9}{'alarmes':>9}")
for r in [0.0, 1.0, 2.0, 3.0, 5.0]:
    res = [avaliar(ruido=r, semente=s) for s in (range(5) if r > 0 else [0])]
    print(f"{r:>8.1f}{np.mean([x[0] for x in res]):>7.1f}%{np.mean([x[1] for x in res]):>5.1f}/{res[0][2]:<3}"
          f"{np.nanmean([x[3] for x in res]):>+8.2f}s{np.mean([x[4] for x in res]):>9.1f}")