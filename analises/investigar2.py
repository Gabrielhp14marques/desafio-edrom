import pandas as pd

df = pd.read_csv("dados/bola.csv")
d = df[df["deteccao"] == 1].copy()
d["largura"] = d["x_max"] - d["x_min"]
d["altura"] = d["y_max"] - d["y_min"]
d["razao"] = d["largura"] / d["altura"]

print("Maximos de x_max e y_max por episodio:")
print(d.groupby("episodio")[["x_max", "y_max"]].max())
print()

e5 = d[d["episodio"] == 5]
fora = e5[(e5["x_max"] > 640) | (e5["y_max"] > 480)]
print("Ep. 5: quadros com caixa fora de 640x480:", len(fora))
print("  de t =", fora["t"].min(), "ate t =", fora["t"].max())
print()

trecho = e5[(e5["t"] >= 15) & (e5["t"] <= 30)]
print("Ep. 5, t entre 15 e 30:")
print("  quadros com deteccao:", len(trecho))
print("  razao largura/altura media:", round(trecho["razao"].mean(), 2))
print("  x_max maximo:", trecho["x_max"].max())
print()
print("Ep. 5, razao largura/altura por faixa de tempo:")
print(e5.groupby(pd.cut(e5["t"], [0, 10, 15, 20, 25, 30, 40]), observed=True)["razao"].agg(["mean", "count"]))