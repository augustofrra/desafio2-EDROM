"""Desafio 2 - Interpretador de queda.

Regra simples baseada no eixo x (frente/trás) e em leituras consecutivas.
Mantém a interface exigida pelo conferir.py.
"""

LIMIAR = 7.0       # m/s²
AMOSTRAS = 5       # leituras consecutivas
LIMIAR_EM_PE = 3.0
AMOSTRAS_EM_PE = 5


class InterpretadorQueda:
    def __init__(self):
        self.estado = 'em_pe'
        self.contador = 0
        self.contador_em_pe = 0

    def processar(self, t, ax, ay, az, gx, gy, gz):
        """Retorna em_pe, caido_frente ou caido_costas."""
        if abs(ax) >= LIMIAR:
            self.contador += 1
            self.contador_em_pe = 0

            if self.contador >= AMOSTRAS:
                if ax < 0:
                    self.estado = 'caido_frente'
                else:
                    self.estado = 'caido_costas'

        elif abs(ax) <= LIMIAR_EM_PE:
            self.contador = 0
            self.contador_em_pe += 1

            if self.contador_em_pe >= AMOSTRAS_EM_PE:
                self.estado = 'em_pe'
        else:
            self.contador = 0
            self.contador_em_pe = 0

        return self.estado
