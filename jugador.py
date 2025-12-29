import pygame
from Raqueta import Raqueta

#Herencia de la clase Raqueta
class Jugador(Raqueta):
    def mover(self, alto_pantalla):
        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_w]:
            self.mover_arriba()
        if teclas[pygame.K_s]:
            self.mover_abajo()

        self.limitar_movimiento(alto_pantalla)
