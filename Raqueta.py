import pygame

class Raqueta:
    def __init__(self, x, y, ancho, alto, velocidad, color):
        self.x = x
        self.y = y
        self.ancho = ancho
        self.alto = alto
        self.velocidad = velocidad
        self.color = color

    def mover_arriba(self):
        self.y -= self.velocidad

    def mover_abajo(self):
        self.y += self.velocidad

    def limitar_movimiento(self, alto_pantalla):
        if self.y < 0:
            self.y = 0
        if self.y + self.alto > alto_pantalla:
            self.y = alto_pantalla - self.alto

    def dibujar(self, pantalla):
        pygame.draw.rect(
            pantalla,
            self.color,
            (self.x, self.y, self.ancho, self.alto)
        )
    # AHORA SÍ ES MÉTODO
    def obtener_rect(self):
        return pygame.Rect(
            self.x,
            self.y,
            self.ancho,
            self.alto
        )
