import pygame
import math
import array

# ==============================================================================
# CAPA VISTA (Arquitectura MVC): Dibujo de la horca, muñeco, palabra y sonidos
# ==============================================================================
class AhorcadoVista:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
        self.pantalla = pygame.display.set_mode((ancho, alto))
        pygame.display.set_caption("Juego del Ahorcado - Arquitectura MVC (UIDE)")
        self.fuente_titulo = pygame.font.SysFont("Arial", 32, bold=True)
        self.fuente_palabra = pygame.font.SysFont("Courier", 42, bold=True)
        self.fuente_media = pygame.font.SysFont("Arial", 20, bold=True)
        self.fuente_pequena = pygame.font.SysFont("Arial", 16)
        self.sonidos = self.crear_sonidos_retro()

    def crear_sonidos_retro(self):
        sonidos = {}
        try:
            pygame.mixer.init(frequency=22050, size=-16, channels=1)
            sonidos["ACIERTO"] = self.generar_tono(700, 0.08)
            sonidos["ERROR"] = self.generar_tono(220, 0.15)
            sonidos["VICTORIA"] = self.generar_tono(980, 0.25)
            sonidos["DERROTA"] = self.generar_tono(140, 0.35)
        except Exception:
            pass
        return sonidos

    def generar_tono(self, frecuencia, duracion):
        sample_rate = 22050
        n_samples = int(sample_rate * duracion)
        buf = array.array("h", [0] * n_samples)
        for i in range(n_samples):
            t = float(i) / sample_rate
            buf[i] = int(12000 * math.sin(2.0 * math.pi * frecuencia * t))
        return pygame.mixer.Sound(buffer=buf)

    def reproducir_sonidos(self, modelo):
        while modelo.eventos_sonido:
            ev = modelo.eventos_sonido.pop(0)
            if ev in self.sonidos:
                self.sonidos[ev].play()

    def dibujar(self, modelo):
        self.reproducir_sonidos(modelo)
        self.pantalla.fill((38, 35, 89))  # Fondo azul pizarra oscuro

        if modelo.estado == "MENU":
            self.dibujar_menu(modelo)
        else:
            # Barra superior de estadísticas
            pygame.draw.rect(self.pantalla, (20, 25, 36), (0, 0, self.ancho, 45))
            info = self.fuente_media.render(
                f"Categoría: {modelo.categoria}   |   Puntos: {modelo.puntaje}   |   Récord: {modelo.record_maximo}   |   Vidas: {modelo.max_errores - modelo.errores}",
                True, (240, 240, 240)
            )
            self.pantalla.blit(info, (25, 62))

            # Dibujar la estructura de la horca y el personaje según los errores
            self.dibujar_muneco(modelo.errores)

            # Construir y dibujar la palabra oculta con guiones (Ej: P _ T H _ N)
            texto_mostrado = ""
            for letra in modelo.palabra_secreta:
                if letra in modelo.letras_adivinadas:
                    texto_mostrado += letra + " "
                else:
                    texto_mostrado += "_ "

            render_palabra = self.fuente_palabra.render(texto_mostrado.strip(), True, (255, 220, 90))
            self.pantalla.blit(render_palabra, (320, 220))

            # Mostrar letras falladas en rojo
            falladas_str = "Letras falladas: " + ", ".join(sorted(modelo.letras_falladas))
            render_falladas = self.fuente_media.render(falladas_str, True, (255, 100, 100))
            self.pantalla.blit(render_falladas, (320, 310))

            instruccion = self.fuente_pequena.render("Presiona cualquier letra (A - Z) en tu teclado para adivinar", True, (180, 190, 210))
            self.pantalla.blit(instruccion, (320, 360))

            if modelo.estado == "VICTORIA":
                self.dibujar_banner("¡PALABRA DESCUBIERTA! (+50 pts)", "Presiona [ENTER] para siguiente palabra o [M] Menú", (40, 160, 80))
            elif modelo.estado == "DERROTA":
                self.dibujar_banner(f"AHORCADO - La palabra era: {modelo.palabra_secreta}", "Presiona [ENTER] para reintentar o [M] Menú", (190, 50, 50))

        pygame.display.flip()

    def dibujar_muneco(self, errores):
        # Base y poste de madera de la horca
        color_azul = (180, 130, 70)
        pygame.draw.line(self.pantalla, color_azul, (60, 440), (220, 440), 8)   # Base
        pygame.draw.line(self.pantalla, color_azul, (100, 440), (100, 110), 8)  # Poste vertical
        pygame.draw.line(self.pantalla, color_azul, (100, 110), (210, 110), 8)  # Travesaño superior
        pygame.draw.line(self.pantalla, (220, 200, 150), (210, 110), (210, 155), 3) # Cuerda

        # Dibujo progresivo del cuerpo según cantidad de errores (1 a 6)
        color_cuerpo = (255, 255, 255)
        if errores >= 1:  # Cabeza
            pygame.draw.circle(self.pantalla, color_cuerpo, (210, 180), 25, 4)
        if errores >= 2:  # Torso
            pygame.draw.line(self.pantalla, color_cuerpo, (210, 205), (210, 300), 4)
        if errores >= 3:  # Brazo izquierdo
            pygame.draw.line(self.pantalla, color_cuerpo, (210, 225), (175, 270), 4)
        if errores >= 4:  # Brazo derecho
            pygame.draw.line(self.pantalla, color_cuerpo, (210, 225), (245, 270), 4)
        if errores >= 5:  # Pierna izquierda
            pygame.draw.line(self.pantalla, color_cuerpo, (210, 300), (180, 365), 4)
        if errores >= 6:  # Pierna derecha
            pygame.draw.line(self.pantalla, color_cuerpo, (210, 300), (240, 365), 4)

    def dibujar_menu(self, modelo):
        titulo = self.fuente_titulo.render("JUEGO DEL AHORCADO - MVC", True, (255, 255, 255))
        cat = self.fuente_media.render(f"Categoría elegida: {modelo.categoria}", True, (255, 220, 50))
        opciones = self.fuente_media.render("Presiona:  [1] Programación   |   [2] Tecnología   |   [3] Países", True, (180, 230, 255))
        record = self.fuente_media.render(f"Récord Guardado en /datos: {modelo.record_maximo} pts", True, (150, 255, 180))
        jugar = self.fuente_titulo.render("Presiona [ESPACIO] para Comenzar", True, (100, 255, 120))

        self.pantalla.blit(titulo, (175, 110))
        self.pantalla.blit(cat, (260, 190))
        self.pantalla.blit(opciones, (130, 240))
        self.pantalla.blit(record, (245, 300))
        self.pantalla.blit(jugar, (155, 380))

    def dibujar_banner(self, titulo, subtitulo, color_fondo):
        pygame.draw.rect(self.pantalla, color_fondo, (0, 460, self.ancho, 90))
        t1 = self.fuente_media.render(titulo, True, (255, 255, 255))
        t2 = self.fuente_pequena.render(subtitulo, True, (240, 240, 240))
        self.pantalla.blit(t1, (180, 475))
        self.pantalla.blit(t2, (210, 510))
