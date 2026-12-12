"""Desafio 2 - Interpretador de queda (versao 3: angulo com histerese de saida)."""
import math

LIMITE_ANGULO = 60.0   # graus de inclinacao para ENTRAR em queda (definicao do enunciado)
LIMITE_SAIDA = 20.0    # graus para SAIR da queda (igual ao de entrada = sem histerese)
AMOSTRAS = 3           # leituras seguidas acima do limite (valor provisorio)


class InterpretadorQueda:
    def __init__(self):
        self.estado = 'em_pe'
        self.contador = 0

    def processar(self, t, ax, ay, az, gx, gy, gz):
        # inclinacao do tronco: positiva para a frente, negativa para tras (graus)
        angulo = math.degrees(math.atan2(-ax, az))

        if self.estado == 'em_pe':
            if abs(angulo) > LIMITE_ANGULO:
                self.contador += 1
            else:
                self.contador = 0
            if self.contador > AMOSTRAS:
                self.estado = 'caido_frente' if angulo > 0 else 'caido_costas'
        else:
            # ja caido: so volta a em_pe quando o tronco estiver quase na vertical
            if abs(angulo) < LIMITE_SAIDA:
                self.estado = 'em_pe'
                self.contador = 0

        return self.estado