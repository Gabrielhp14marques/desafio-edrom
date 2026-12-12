"""Desafio 2 - Interpretador de queda (versao 4: angulo, histerese e persistencia em segundos)."""
import math

LIMITE_ANGULO = 60.0   # graus de inclinacao para ENTRAR em queda (definicao do enunciado)
LIMITE_SAIDA = 20.0    # graus para SAIR da queda (tronco quase vertical, "terminou de levantar")
PERSISTENCIA = 0.10    # segundos acima do limite antes de declarar queda (valor provisorio)
TOLERANCIA = 1e-6      # evita erro de arredondamento ao comparar tempos


class InterpretadorQueda:
    def __init__(self):
        self.estado = 'em_pe'
        self.t_inicio = None      # instante em que o angulo passou do limite

    def processar(self, t, ax, ay, az, gx, gy, gz):
        # inclinacao do tronco: positiva para a frente, negativa para tras (graus)
        angulo = math.degrees(math.atan2(-ax, az))

        if self.estado == 'em_pe':
            if abs(angulo) > LIMITE_ANGULO:
                if self.t_inicio is None:
                    self.t_inicio = t
                if t - self.t_inicio >= PERSISTENCIA - TOLERANCIA:
                    self.estado = 'caido_frente' if angulo > 0 else 'caido_costas'
            else:
                self.t_inicio = None
        else:
            # ja caido: so volta a em_pe quando o tronco estiver quase na vertical
            if abs(angulo) < LIMITE_SAIDA:
                self.estado = 'em_pe'
                self.t_inicio = None

        return self.estado