"""Desafio 3 - Máquina de estados.

Escolha o tipo de máquina de estados e implemente aqui.
Pode criar outros arquivos, mas a classe abaixo é a que será chamada.
"""


class MaquinaEstados:
    def __init__(self):
        self.estado = 'parado'

    def passo(self, t, bola_vista, lado, perto, queda):
        """Chamado 10 vezes por segundo.

        Entrada: t (s), bola_vista (bool), lado ('esquerda'/'centro'/'direita'),
                 perto (bool), queda ('em_pe'/'caido_frente'/'caido_costas').
        Saída: a ação desta passada, uma de:
               'andar', 'procurar', 'parar', 'levantar_frente', 'levantar_costas'.
        """
        return 'parar'
