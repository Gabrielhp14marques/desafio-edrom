import sys
import pandas as pd
import matplotlib.pyplot as plt

sys.path.insert(0, "modelos")
sys.path.insert(0, "referencia")
import desafio2_queda_kit as m
df = pd.read_csv("dados/queda.csv")
valores = [1, 2, 3, 5, 8, 10, 15, 20, 25, 30]
JANELA_ANTES = 1.0   # detectar ate 1 s antes do rotulo conta como deteccao antecipada


def avaliar():
    certos = total = 0
    atrasos, lado_errado, detectadas, n_quedas, alarmes = [], 0, 0, 0, 0
    for ep, g in df.groupby("episodio"):
        g = g.reset_index(drop=True)
        it = m.InterpretadorQueda()
        g["pred"] = [it.processar(*r) for r in g[["t", "ax", "ay", "az", "gx", "gy", "gz"]].itertuples(index=False)]
        certos += (g["pred"] == g["rotulo_real"]).sum()
        total += len(g)

        # quedas reais (blocos continuos com rotulo diferente de em_pe)
        bloco = (g["rotulo_real"] != g["rotulo_real"].shift()).cumsum()
        janelas = []
        for _, x in g.groupby(bloco):
            rot = x["rotulo_real"].iloc[0]
            if rot == "em_pe":
                continue
            t0, t1 = x["t"].iloc[0], x["t"].iloc[-1]
            janelas.append((t0 - JANELA_ANTES, t1))
            n_quedas += 1
            w = g[(g["t"] >= t0 - JANELA_ANTES) & (g["t"] <= t1) & (g["pred"] != "em_pe")]
            if len(w):
                detectadas += 1
                atrasos.append(w["t"].iloc[0] - t0)
                lado_errado += (w["pred"].iloc[0] != rot)

        # alarmes falsos: trechos "caido" que nao tocam nenhuma janela de queda real
        run = (g["pred"] != g["pred"].shift()).cumsum()
        for _, x in g.groupby(run):
            if x["pred"].iloc[0] == "em_pe":
                continue
            a, b = x["t"].iloc[0], x["t"].iloc[-1]
            if not any(a <= j1 and b >= j0 for j0, j1 in janelas):
                alarmes += 1
    media = sum(atrasos) / len(atrasos) if atrasos else float("nan")
    pior = max(atrasos) if atrasos else float("nan")
    return 100 * certos / total, detectadas, n_quedas, lado_errado, media, pior, alarmes


res = []
print(f"{'amostras':>9}{'acerto':>8}{'detect.':>9}{'lado err':>9}{'atraso med':>11}{'atraso pior':>12}{'alarmes':>8}")
for v in valores:
    m.AMOSTRAS = v
    ac, det, nq, le, med, pior, al = avaliar()
    res.append((v, med, al))
    print(f"{v:>9}{ac:>7.1f}%{det:>5}/{nq:<3}{le:>9}{med:>+10.2f}s{pior:>+11.2f}s{al:>8}")

plt.plot([r[2] for r in res], [r[1] for r in res], marker="o")
for v, med, al in res:
    plt.annotate(str(v), (al, med), textcoords="offset points", xytext=(4, 4), fontsize=8)
plt.xlabel("Alarmes falsos")
plt.ylabel("Tempo medio para detectar (s)")
plt.title("Desafio 2: atraso x alarmes falsos (variando AMOSTRAS)")
plt.savefig("graficos/desafio2_atraso_alarmes.png", dpi=120)
print("Grafico salvo.")