"""Desafio 3 - Maquina de estados hierarquica (HFSM) com dois grupos.

    RECUPERACAO  (prioridade maxima)       NORMAL
      levantando_frente                      procurando
      levantando_costas                      andando
      esperando (1,5 s parado)               parado

Regra do GRUPO (vale para qualquer estado, dentro ou fora dele):
    queda != 'em_pe'  ->  entra em RECUPERACAO / levantando_(frente|costas)
Regras dentro de RECUPERACAO:
    levantando_*  --(voltou a ficar em pe)-->  esperando        [anota o instante]
    esperando     --(passaram 1,5 s)------->   sai para NORMAL
Regras dentro de NORMAL (a cada passo):
    sem bola -> procurando ; bola perto -> parado ; senao -> andando
"""

ESPERA_APOS_LEVANTAR = 1.5   # segundos parado depois de levantar (enunciado)
TOLERANCIA = 1e-6            # evita erro de arredondamento ao comparar tempos

# acao enviada ao robo em cada estado
ACAO = {
    'levantando_frente': 'levantar_frente',
    'levantando_costas': 'levantar_costas',
    'esperando': 'parar',
    'procurando': 'procurar',
    'andando': 'andar',
    'parado': 'parar',
}


class MaquinaEstados:
    def __init__(self):
        self.grupo = 'normal'
        self.estado = 'parado'
        self.t_levantou = None     # instante em que o robo voltou a ficar em pe
        self.t_anterior = None

    def passo(self, t, bola_vista, lado, perto, queda):
        # Se o tempo voltou para tras (novo cenario/episodio), recomeca do zero
        if self.t_anterior is not None and t < self.t_anterior:
            self.grupo, self.estado, self.t_levantou = 'normal', 'parado', None
        self.t_anterior = t

        if queda != 'em_pe':
            # transicao do GRUPO: vale para qualquer estado
            self.grupo = 'recuperacao'
            self.estado = 'levantando_frente' if queda == 'caido_frente' else 'levantando_costas'
        elif self.grupo == 'recuperacao':
            self._dentro_da_recuperacao(t)

        if self.grupo == 'normal':
            self._dentro_do_normal(bola_vista, perto)

        return ACAO[self.estado]

    def _dentro_da_recuperacao(self, t):
        if self.estado in ('levantando_frente', 'levantando_costas'):
            self.estado = 'esperando'
            self.t_levantou = t                      # acao de entrada: inicia o relogio
        if t - self.t_levantou >= ESPERA_APOS_LEVANTAR - TOLERANCIA:
            self.grupo = 'normal'                    # sai da recuperacao

    def _dentro_do_normal(self, bola_vista, perto):
        if not bola_vista:
            self.estado = 'procurando'
        elif perto:
            self.estado = 'parado'
        else:
            self.estado = 'andando'