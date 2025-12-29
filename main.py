import pygame
import sys

from Pelota import Pelota
from jugador import Jugador
from Cpu import CPU


class Pong:
    def __init__(self):
        # Inicializar pygame
        pygame.init()

        # Dimensiones de la pantalla
        self.ANCHO = 800
        self.ALTO = 400

        # Ventana
        self.pantalla = pygame.display.set_mode((self.ANCHO, self.ALTO))
        pygame.display.set_caption("Pong POO")

        # Reloj (FPS)
        self.clock = pygame.time.Clock()

        # Marcador y estado del juego
        self.puntos_jugador = 0
        self.puntos_cpu = 0
        self.PUNTAJE_MAX = 7
        self.ganador = None

        # Fuente
        self.fuente = pygame.font.SysFont("Arial", 32)

        # Objetos del juego
        self.pelota = Pelota(
            self.ANCHO // 2,
            self.ALTO // 2,
            10,
            5,
            5,
            (255, 255, 255)
        )

        self.jugador = Jugador(
            20,
            self.ALTO // 2 - 50,
            10,
            100,
            6,
            (255, 255, 255)
        )

        self.cpu = CPU(
            self.ANCHO - 30,
            self.ALTO // 2 - 50,
            10,
            100,
            5,
            (255, 255, 255)
        )

    # LÓGICA DEL JUEGO
 

    def colisiones(self):
        if self.pelota.obtener_rect().colliderect(self.jugador.obtener_rect()):
            self.pelota.rebote_horizontal()

        if self.pelota.obtener_rect().colliderect(self.cpu.obtener_rect()):
            self.pelota.rebote_horizontal()

    def verificar_punto(self):
        if self.pelota.x < 0:
            self.puntos_cpu += 1
            self.pelota.reiniciar(self.ANCHO // 2, self.ALTO // 2)

        elif self.pelota.x > self.ANCHO:
            self.puntos_jugador += 1
            self.pelota.reiniciar(self.ANCHO // 2, self.ALTO // 2)

        if self.puntos_jugador == self.PUNTAJE_MAX:
            self.ganador = "JUGADOR"
        elif self.puntos_cpu == self.PUNTAJE_MAX:
            self.ganador = "CPU"


    # DIBUJO
 

    def dibujar_marcador(self):
        texto = self.fuente.render(
            f"{self.puntos_jugador}   |   {self.puntos_cpu}",
            True,
            (255, 255, 255)
        )
        self.pantalla.blit(
            texto,
            (self.ANCHO // 2 - texto.get_width() // 2, 20)
        )

    def dibujar_ganador(self):
        texto = self.fuente.render(
            f"GANA {self.ganador}",
            True,
            (255, 255, 255)
        )
        self.pantalla.blit(
            texto,
            (
                self.ANCHO // 2 - texto.get_width() // 2,
                self.ALTO // 2 - texto.get_height() // 2
            )
        )

    # BUCLE PRINCIPAL

    def ejecutar(self):
        while True:
            self.clock.tick(60)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            # Lógica (solo si no hay ganador)
            if self.ganador is None:
                self.jugador.mover(self.ALTO)
                self.cpu.mover(self.pelota, self.ALTO)

                self.pelota.mover()
                self.pelota.rebote_vertical(self.ALTO)

                self.colisiones()
                self.verificar_punto()

            # Dibujo
            self.pantalla.fill((0, 0, 0))
            self.pelota.dibujar(self.pantalla)
            self.jugador.dibujar(self.pantalla)
            self.cpu.dibujar(self.pantalla)
            self.dibujar_marcador()

            if self.ganador:
                self.dibujar_ganador()

            pygame.display.flip()


# -------------------------
# EJECUCIÓN
# -------------------------
if __name__ == "__main__":
    Pong().ejecutar()
