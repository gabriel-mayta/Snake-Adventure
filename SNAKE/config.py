# config.py


class GameConfig:

    # Clase encargada de manejar las configuraciones
    # que pueden cambiar durante la ejecución del juego
    def __init__(self):

        # Volumen de la música del juego
        self.music_volume=0.5

        # Volumen de los efectos de sonido
        self.sfx_volume=0.7

        # Controla si se muestra la cuadrícula del mapa
        self.show_grid=False



# Instancia global de configuración
# Se utiliza para acceder a las opciones desde otros archivos
config=GameConfig()