# Libreria que dibuja graficos y detecta colisiones
import pygame
# Definicion de la clase 
class Pelota:
    #Constructor 
    def __init__(self, x, y, radio, vel_x, vel_y, color):
        #Atributos de la clase
        self.x = x
        self.y = y
        self.radio = radio
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.color = color
    #Metodos de la clase
    #Movimiento de la pelota
    def mover(self):
        self.x += self.vel_x
        self.y += self.vel_y
    #Rebote en vertical de arriba y abajo
    def rebote_vertical(self, alto_pantalla):
        if self.y - self.radio <= 0 or self.y + self.radio >= alto_pantalla:
            self.vel_y *= -1

    def rebote_horizontal(self):
        self.vel_x *= -1

    def dibujar(self, pantalla):
        pygame.draw.circle(
            pantalla,
            self.color,
            (int(self.x), int(self.y)),
            self.radio
        )

    def reiniciar(self, x, y):
        self.x = x
        self.y = y
        self.rebote_horizontal()

    # ✅ AHORA SÍ EXISTE PARA LA COLISIÓN
    def obtener_rect(self):
        return pygame.Rect(
            self.x - self.radio,
            self.y - self.radio,
            self.radio * 2,
            self.radio * 2
        )
