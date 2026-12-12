import sys
import pandas as pd

sys.path.insert(0, "modelos")
sys.path.insert(0, "referencia")
import desafio2_queda_kit as m

df0 = pd.read_csv("dados/queda.csv")
AMPLITUDE = 8.0          # m/s2 somados em ax durante o esbarrao (premissa minha)
DURACOES = [0.1, 0.2, 0.4, 0.6, 1.0]   # s
AMOSTRAS = [1, 3, 5, 10, 20, 30]
ESPACO = 4.0             # s entre esbarroes
MARGEM = 2.0             # s livres de queda ao redor de cada esbarrao


def posicoes(g, dur):
    """Instantes em que o robo esta em pe MARGEM s antes e depois do esbarrao."""
    ok = (g["rotulo_real"] == "em_pe").to_numpy()
    t = g["t"].to_numpy()
    pos, ultimo = [], -1e9
    for i in range(len(g)):
        if t[i] < 3 or t[i] - ultimo < ESPACO:
            continue
        a = (t >= t[i] - MARGEM) & (t <= t[i] + dur + MARGEM)
        if ok[a].all() and a.sum() > 0:
            pos.append(t[i]); ultimo = t[i]
    return pos


def com_esbarroes(dur):
    out = []
    n = 0
    for ep, g in df0.groupby("episodio"):
        g = g.reset_index(drop=True).copy()
        pos = posicoes(g, dur)
        for p in pos:
            sel = (g["t"] >= p) & (g["t"] < p + dur)
            g.loc[sel, "ax"] = g.loc[sel, "ax"] + AMPLITUDE
            n += 1
        out.append((g, pos, dur))
    return out, n


def contar_alarmes(episodios):
    """Quantos esbarroes fizeram o interpretador dizer 'caido' (ate 1 s depois do inicio)."""
    alarmes = 0
    for g, pos, dur in episodios:
        it = m.InterpretadorQueda()
        pred = [it.processar(*r) for r in g[["t", "ax", "ay", "az", "gx", "gy", "gz"]].itertuples(index=False)]
        g = g.assign(pred=pred)
        for p in pos:
            w = g[(g["t"] >= p) & (g["t"] <= p + dur + 1.0)]
            alarmes += int((w["pred"] != "em_pe").any())
    return alarmes


print(f"Esbarrao = pulso de +{AMPLITUDE} m/s2 em ax (az nao muda). Limiar do kit: {m.LIMIAR}")
print(f"{'duracao':>8}{'n esb.':>8}" + "".join(f"{'am='+str(a):>8}" for a in AMOSTRAS))
for dur in DURACOES:
    eps, n = com_esbarroes(dur)
    linha = []
    for a in AMOSTRAS:
        m.AMOSTRAS = a
        linha.append(contar_alarmes(eps))
    print(f"{dur:>7.1f}s{n:>8}" + "".join(f"{x:>8}" for x in linha))