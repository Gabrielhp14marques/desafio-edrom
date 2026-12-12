import sys

sys.path.insert(0, "modelos")
from desafio3_maquina import MaquinaEstados

PASSO = 0.1


def rodar(m, trechos, t0=0.0):
    """trechos: lista de (n_passos, bola_vista, lado, perto, queda). Devolve a lista de acoes."""
    acoes, t = [], t0
    for n, vista, lado, perto, queda in trechos:
        for _ in range(n):
            acoes.append(m.passo(round(t, 3), vista, lado, perto, queda))
            t += PASSO
    return acoes


def conferir(nome, obtido, esperado):
    ok = obtido == esperado
    print(("OK    " if ok else "FALHOU"), nome)
    if not ok:
        print("   esperado:", esperado)
        print("   obtido:  ", obtido)


# 1) Cai de novo durante a espera: a espera recomeca quando voltar a ficar em pe
a = rodar(MaquinaEstados(), [(3, 1, "centro", 0, "caido_frente"), (5, 1, "centro", 0, "em_pe"),
                             (3, 1, "centro", 0, "caido_costas"), (20, 1, "centro", 0, "em_pe")])
conferir("queda durante a espera", a,
         ["levantar_frente"] * 3 + ["parar"] * 5 + ["levantar_costas"] * 3 + ["parar"] * 15 + ["andar"] * 5)

# 2) Queda tem prioridade sobre bola perto
a = rodar(MaquinaEstados(), [(3, 1, "centro", 1, "caido_frente")])
conferir("queda com bola perto", a, ["levantar_frente"] * 3)

# 3) Bola some (mesmo que a ultima leitura fosse 'perto'): procurar
a = rodar(MaquinaEstados(), [(3, 1, "centro", 1, "em_pe"), (3, 0, "centro", 1, "em_pe")])
conferir("bola perto que some", a, ["parar"] * 3 + ["procurar"] * 3)

# 4) Muda o tipo de queda no meio do levantar
a = rodar(MaquinaEstados(), [(2, 0, "centro", 0, "caido_frente"), (2, 0, "centro", 0, "caido_costas")])
conferir("queda frente -> costas", a, ["levantar_frente"] * 2 + ["levantar_costas"] * 2)

# 5) Espera acaba com a bola perto: continua parado
a = rodar(MaquinaEstados(), [(2, 1, "centro", 1, "caido_frente"), (20, 1, "centro", 1, "em_pe")])
conferir("espera com bola perto", a, ["levantar_frente"] * 2 + ["parar"] * 20)

# 6) Espera acaba sem bola: procurar
a = rodar(MaquinaEstados(), [(2, 0, "esquerda", 0, "caido_costas"), (20, 0, "esquerda", 0, "em_pe")])
conferir("espera sem bola", a, ["levantar_costas"] * 2 + ["parar"] * 15 + ["procurar"] * 5)

# 7) Primeiro passo ja caido
a = rodar(MaquinaEstados(), [(2, 0, "centro", 0, "caido_frente")])
conferir("comeca caido", a, ["levantar_frente"] * 2)

# 8) Mesma instancia reutilizada: o tempo volta a zero no meio da espera
m = MaquinaEstados()
rodar(m, [(2, 1, "centro", 0, "caido_frente"), (3, 1, "centro", 0, "em_pe")], t0=50.0)
a = rodar(m, [(3, 1, "centro", 0, "em_pe")], t0=0.0)
conferir("tempo volta a zero (novo cenario)", a, ["andar"] * 3)

# 9) Queda "pisca": 1 passo em pe entre duas quedas
a = rodar(MaquinaEstados(), [(2, 1, "centro", 0, "caido_frente"), (1, 1, "centro", 0, "em_pe"),
                             (2, 1, "centro", 0, "caido_frente")])
conferir("queda pisca", a, ["levantar_frente"] * 2 + ["parar"] + ["levantar_frente"] * 2)