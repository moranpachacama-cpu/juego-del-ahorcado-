import random
from models.gestor_datos import GestorDatos

# ==============================================================================
# CAPA MODELO (Arquitectura MVC): Reglas del juego y manejo de palabras
# ==============================================================================
class AhorcadoModelo:
    def __init__(self):
        self.estado = "MENU"  # MENU, JUGANDO, VICTORIA, DERROTA
        self.categoria = "PROGRAMACION"
        self.puntaje = 0
        self.racha = 0
        self.eventos_sonido = []

        # Conecta con el módulo independiente de guardado de datos
        self.gestor = GestorDatos("datos")
        self.record_maximo = self.gestor.cargar_record()
        self.banco_palabras = {
            "PROGRAMACION": ["FUNCION", "CLASE", "OBJETO",],
            "TECNOLOGIA": ["SERVIDOR", "INTERNET", "HARDWARE", "SOFTWARE", "TECLADO", "PROCESADOR", "PANTALLA"],
            "PAISES": ["ECUADOR", "COLOMBIA", "ARGENTINA", "ESPANA", "MEXICO", "CANADA", "JAPON"]
        }
        self.reiniciar_ronda()

    def reiniciar_ronda(self):
        self.palabra_secreta = random.choice(self.banco_palabras[self.categoria])
        self.letras_adivinadas = set()
        self.letras_falladas = set()
        self.errores = 0
        self.max_errores = 6
        self.eventos_sonido.clear()

    def procesar_letra(self, letra):
        if self.estado != "JUGANDO":
            return

        letra = letra.upper()
        if letra in self.letras_adivinadas or letra in self.letras_falladas:
            return

        if letra in self.palabra_secreta:
            self.letras_adivinadas.add(letra)
            self.puntaje += 15
            self.eventos_sonido.append("ACIERTO")

            gano = all(caracter in self.letras_adivinadas for caracter in self.palabra_secreta)

            if gano:
                self.puntaje += 50
                self.racha += 1
                if self.puntaje > self.record_maximo:
                    self.record_maximo = self.puntaje
                    self.gestor.guardar_record(self.record_maximo)
                
                self.estado = "VICTORIA"
                self.eventos_sonido.append("VICTORIA")
                self.gestor.registrar_partida(
                    self.categoria, self.palabra_secreta, self.errores, self.puntaje, "VICTORIA"
                )
        else:
            self.letras_falladas.add(letra)
            self.errores += 1
            self.eventos_sonido.append("ERROR")

            if self.errores >= self.max_errores:
                self.racha = 0
                self.estado = "DERROTA"
                self.eventos_sonido.append("DERROTA")
                self.gestor.registrar_partida(
                    self.categoria, self.palabra_secreta, self.errores, self.puntaje, "DERROTA"
                )
                self.puntaje = 0
