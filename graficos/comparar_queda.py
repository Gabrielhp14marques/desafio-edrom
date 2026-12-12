import sys
import pandas as pd
import matplotlib.pyplot as plt

sys.path.insert(0, "modelos")
sys.path.insert(0, "referencia")
import desafio2_queda_kit as kit      # regra do kit (copia, usa AMOSTRAS)
import desafio2_queda as novo         # regra por angulo (usa o valor de PERSISTENCIA do arquivo)

df0 = pd.read_csv("dados/queda.csv")
COLS = ["t", "ax", "ay", "az", "gx", "gy", "gz"]
JANELA_ANTES = 1.0
ESPACO, MARGEM = 4.0, 2.0
CASOS = [(8.0, 0.4), (12.0, 0.4), (8.0, 1.0), (12.0, 1.0)]   # (amplitude m/s2, duracao s)


def rodar(mod, g):
    it = mod.InterpretadorQueda()
    return [it.processar(*r) for r in g[COLS].itertuples(index=False)]


def atraso_e_acerto(mod):
    certos = total = 0
    atrasos = []
    for ep, g in df0.groupby("episodio"):
        g = g.reset_index(drop=True)
        g["pred"] = rodar(mod, g)
        certos += (g["pred"] == g["rotulo_real"]).sum()
        total += len(g)
        bloco = (g["rotulo_real"] != g["rotulo_real"].shift()).cumsum()
        for _, x in g.groupby(bloco):
            if x["rotulo_real"].iloc[0] == "em_pe":
                continue
            t0, t1 = x["t"].iloc[0], x["t"].iloc[-1]
            w = g[(g["t"] >= t0 - JANELA_ANTES) & (g["t"] <= t1) & (g["pred"] != "em_pe")]
            if len(w):
                atrasos.append(w["t"].iloc[0] - t0)
    return 100 * certos / total, sum(atrasos) / len(atrasos)


def posicoes(g, dur):
    ok = (g["rotulo_real"] == "em_pe").to_numpy()
    t = g["t"].to_numpy()
    pos, ultimo = [], -1e9
    for i in range(len(g)):
        if t[i] < 3 or t[i] - ultimo < ESPACO:
            continue
        a = (t >= t[i] - MARGEM) & (t <= t[i] + dur + MARGEM)
        if ok[a].all():
            pos.append(t[i]); ultimo = t[i]
    return pos


def alarmes_esbarrao(mod, amp, dur):
    falsos = total = 0
    for ep, g in df0.groupby("episodio"):
        g = g.reset_index(drop=True).copy()
        pos = posicoes(g, dur)
        for p in pos:
            sel = (g["t"] >= p) & (g["t"] < p + dur)
            g.loc[sel, "ax"] = g.loc[sel, "ax"] + amp
        g["pred"] = rodar(mod, g)
        for p in pos:
            w = g[(g["t"] >= p) & (g["t"] <= p + dur + 1.0)]
            falsos += int((w["pred"] != "em_pe").any())
            total += 1
    return falsos, total


def linha(nome, mod):
    ac, atraso = atraso_e_acerto(mod)
    al = [alarmes_esbarrao(mod, a, d) for a, d in CASOS]
    print(f"{nome:<22}{ac:>6.1f}%{atraso:>+9.2f}s" + "".join(f"{f:>9}" for f, _ in al))
    return atraso, al[1][0]     # curva: esbarrao de +12 m/s2 por 0,4 s


print("Alarmes = esbarroes (de ~29) tratados como queda. Colunas: amplitude/duracao do esbarrao")
cab = "".join(f"{'+'+str(int(a))+'/'+str(d)+'s':>9}" for a, d in CASOS)
print(f"{'regra':<22}{'acerto':>7}{'atraso':>10}" + cab)

curva_kit, curva_ang = [], []
for am in [1, 5, 10, 20, 30]:
    kit.AMOSTRAS = am
    curva_kit.append((am,) + linha(f"kit, amostras={am}", kit))
for lim in [30, 40, 45, 50, 55, 60]:
    novo.LIMITE_ANGULO = lim
    curva_ang.append((lim,) + linha(f"angulo, limite={lim}", novo))

plt.plot([c[2] for c in curva_kit], [c[1] for c in curva_kit], "o-", label="kit (varia AMOSTRAS)")
plt.plot([c[2] for c in curva_ang], [c[1] for c in curva_ang], "s-",
         label=f"angulo (varia o limite, persistencia {novo.PERSISTENCIA} s)")
for c in curva_kit:
    plt.annotate(str(c[0]), (c[2], c[1]), textcoords="offset points", xytext=(4, 4), fontsize=8)
for c in curva_ang:
    plt.annotate(str(c[0]), (c[2], c[1]), textcoords="offset points", xytext=(4, -10), fontsize=8)
plt.xlabel("Alarmes falsos (esbarroes simulados de +12 m/s2 por 0,4 s)")
plt.ylabel("Tempo medio para detectar (s)")
plt.title("Desafio 2: atraso x alarmes falsos")
plt.legend()
plt.savefig("graficos/desafio2_comparacao.png", dpi=120)
print("Grafico salvo.")