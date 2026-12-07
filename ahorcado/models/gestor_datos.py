import os
import json
from datetime import datetime

# ==============================================================================
# MÓDULO DE PERSISTENCIA: Gestiona el guardado de récords e historial en disco
# ==============================================================================
class GestorDatos:
    def __init__(self, carpeta="datos"):
        self.carpeta = carpeta
        self.archivo_record = os.path.join(self.carpeta, "record.txt")
        self.archivo_historial = os.path.join(self.carpeta, "historial_partidas.json")
        self.asegurar_carpeta()

    def asegurar_carpeta(self):
        # Crea la carpeta 'datos/' automáticamente si no existe
        if not os.path.exists(self.carpeta):
            os.makedirs(self.carpeta)

    def cargar_record(self):
        # Lee el récord máximo guardado previamente
        if os.path.exists(self.archivo_record):
            try:
                with open(self.archivo_record, "r", encoding="utf-8") as f:
                    return int(f.read().strip())
            except ValueError:
                return 0
        return 0

    def guardar_record(self, nuevo_record):
        self.asegurar_carpeta()
        try:
            with open(self.archivo_record, "w", encoding="utf-8") as f:
                f.write(str(nuevo_record))
        except IOError:
            pass

    def registrar_partida(self, categoria, palabra, errores, puntaje, resultado):
        # Guarda cada partida terminada en formato JSON estructurado
        self.asegurar_carpeta()
        historial = self.leer_historial()

        nueva_entrada = {
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "categoria": categoria,
            "palabra": palabra,
            "errores": errores,
            "puntaje": puntaje,
            "resultado": resultado
        }
        historial.append(nueva_entrada)

        try:
            with open(self.archivo_historial, "w", encoding="utf-8") as f:
                json.dump(historial, f, indent=4, ensure_ascii=False)
        except IOError:
            pass

    def leer_historial(self):
        if os.path.exists(self.archivo_historial):
            try:
                with open(self.archivo_historial, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []
