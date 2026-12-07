import pygame
from models.ahorcado_modelo import AhorcadoModelo
from views.ahorcado_vista import AhorcadoVista
from controllers.ahorcado_controlador import AhorcadoControlador

def iniciar():
    try:
        pygame.init()
        ANCHO, ALTO = 1200, 550

        modelo = AhorcadoModelo()
        vista = AhorcadoVista(ANCHO, ALTO)
        controlador = AhorcadoControlador(modelo, vista)

        controlador.ejecutar()
    except Exception as e:
        print(f"Error al ejecutar el juego: {e}")
    finally:
        pygame.quit()

if __name__ == "__main__":
    iniciar()
