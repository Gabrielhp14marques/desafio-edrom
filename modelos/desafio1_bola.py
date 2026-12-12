"""Desafio 1 - Interpretador da bola (versao 3: geometria da camera, espera curta e protecao de entrada)."""
import math

LARGURA, ALTURA = 640, 480
FOV_GRAUS = 70.0          # abertura horizontal da camera
DIAMETRO_BOLA = 0.14      # metros
ALTURA_CAMERA = 0.45      # metros (valor do enunciado)
LIMITE_PERTO = 0.5        # metros (perto ate 0,5 m)
LIMITE_CENTRO_GRAUS = 10.0
ESPERA = 3                # quadros sem deteccao antes de declarar bola perdida

# distancia focal em pixels
F = (LARGURA / 2) / math.tan(math.radians(FOV_GRAUS / 2))


def _caixa_utilizavel(x_min, y_min, x_max, y_max):
    """False se a caixa nao permite calcular nada (vazia, NaN ou sem tamanho)."""
    valores = (x_min, y_min, x_max, y_max)
    if any(v is None or v != v for v in valores):      # None ou NaN
        return False
    return (x_max - x_min) > 0 and (y_max - y_min) > 0


class InterpretadorBola:
    def __init__(self):
        self.bola_vista = False
        self.lado = 'centro'
        self.perto = False
        self.distancia = None
        self.quadros_sem_bola = 0

    def processar(self, t, deteccao, x_min, y_min, x_max, y_max):
        # Uma "deteccao" com caixa inutilizavel conta como falha do detector
        usar = bool(deteccao) and _caixa_utilizavel(x_min, y_min, x_max, y_max)

        if usar:
            self.bola_vista = True
            self.quadros_sem_bola = 0

            # Lado: posicao horizontal vira um angulo
            x = (x_min + x_max) / 2
            angulo = math.degrees(math.atan((x - LARGURA / 2) / F))
            if angulo < -LIMITE_CENTRO_GRAUS:
                self.lado = 'esquerda'
            elif angulo > LIMITE_CENTRO_GRAUS:
                self.lado = 'direita'
            else:
                self.lado = 'centro'

            # Distancia: tamanho aparente da bola (media de largura e altura)
            tamanho_px = ((x_max - x_min) + (y_max - y_min)) / 2
            reta = F * DIAMETRO_BOLA / tamanho_px
            self.distancia = math.sqrt(max(reta ** 2 - ALTURA_CAMERA ** 2, 0.0))
            self.perto = self.distancia <= LIMITE_PERTO
        else:
            self.quadros_sem_bola += 1
            if self.quadros_sem_bola > ESPERA:
                self.bola_vista = False
                self.perto = False
                self.distancia = None

        return {'bola_vista': self.bola_vista, 'lado': self.lado,
                'perto': self.perto,
                'distancia_m': self.distancia if self.bola_vista else None}