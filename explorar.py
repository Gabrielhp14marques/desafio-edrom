import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dados/bola.csv")
print("Linhas no total:", len(df))
print("Episodios:", df["episodio"].nunique())
print("Quadros com deteccao:", int(df["deteccao"].sum()))
print("Quadros com bola visivel de verdade:", int(df["bola_vista_real"].sum()))

# So quadros em que a bola esta visivel e o detector a achou
v = df[(df["deteccao"] == 1) & (df["bola_vista_real"] == 1)].copy()
v["largura"] = v["x_max"] - v["x_min"]
v["altura"] = v["y_max"] - v["y_min"]

print()
print("Resumo da caixa (pixels) e distancia real (m):")
print(v[["largura", "altura", "distancia_real"]].describe())

print()
print("Distancia real quando perto_real = 0 ou 1:")
print(v.groupby("perto_real")["distancia_real"].agg(["min", "max", "mean"]))

plt.scatter(v["distancia_real"], v["largura"], s=4)
plt.xlabel("Distancia real (m)")
plt.ylabel("Largura da caixa (pixels)")
plt.title("Largura da caixa x distancia real")
plt.savefig("graficos/explorar_largura_distancia.png", dpi=120)
print()
print("Grafico salvo em graficos/explorar_largura_distancia.png")