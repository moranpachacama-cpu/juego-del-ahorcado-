import pygame
import sys

# ==============================================================================
# CAPA CONTROLADOR (Arquitectura MVC): Bucle principal y eventos del teclado
# ==============================================================================
class AhorcadoControlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
        self.reloj = pygame.time.Clock()

    def ejecutar(self):
        # Bucle principal (Game Loop)
        while True:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                elif evento.type == pygame.KEYDOWN:
                    if self.modelo.estado == "MENU":
                        if evento.key == pygame.K_1: self.modelo.categoria = "PROGRAMACION"
                        elif evento.key == pygame.K_2: self.modelo.categoria = "TECNOLOGIA"
                        elif evento.key == pygame.K_3: self.modelo.categoria = "PAISES"
                        elif evento.key == pygame.K_SPACE:
                            self.modelo.reiniciar_ronda()
                            self.modelo.estado = "JUGANDO"

                    elif self.modelo.estado == "JUGANDO":
                        # Verifica si la tecla presionada es una letra del abecedario (A-Z)
                        if evento.unicode.isalpha():
                            self.modelo.procesar_letra(evento.unicode)

                    elif self.modelo.estado in ("VICTORIA", "DERROTA"):
                        if evento.key == pygame.K_RETURN:
                            self.modelo.reiniciar_ronda()
                            self.modelo.estado = "JUGANDO"
                        elif evento.key == pygame.K_m:
                            self.modelo.estado = "MENU"

            self.vista.dibujar(self.modelo)
            self.reloj.tick(30)
