from Raqueta import Raqueta

class CPU(Raqueta):
    def mover(self, pelota, alto_pantalla):
        centro_raqueta = self.y + self.alto / 2

        if pelota.y < centro_raqueta:
            self.mover_arriba()
        elif pelota.y > centro_raqueta:
            self.mover_abajo()

        self.limitar_movimiento(alto_pantalla)
