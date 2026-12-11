"""Desafio 2 - Interpretador de queda (versao 2: angulo de inclinacao)."""
import math

LIMITE_ANGULO = 60.0   # graus de inclinacao do tronco (definicao de "caido" no enunciado)
AMOSTRAS = 3           # leituras seguidas acima do limite (valor provisorio)


class InterpretadorQueda:
    def __init__(self):
        self.estado = 'em_pe'
        self.contador = 0

    def processar(self, t, ax, ay, az, gx, gy, gz):
        # inclinacao do tronco: positiva para a frente, negativa para tras (graus)
        angulo = math.degrees(math.atan2(-ax, az))

        if abs(angulo) > LIMITE_ANGULO:
            self.contador += 1
        else:
            self.contador = 0
            self.estado = 'em_pe'

        if self.contador > AMOSTRAS:
            self.estado = 'caido_frente' if angulo > 0 else 'caido_costas'

        return self.estado