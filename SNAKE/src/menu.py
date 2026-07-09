# src/menu.py

import pygame
from constants import *


class MainMenu:

    # Constructor del menú principal
    def __init__(self):

        # Fuentes utilizadas para los textos del menú
        self.font_title=pygame.font.SysFont(
            "Arial",
            64,
            bold=True
        )

        self.font_sub=pygame.font.SysFont(
            "Arial",
            32
        )


    # Controla las acciones del teclado en el menú
    def handle_event(self,event):

        # Comprueba si se presionó una tecla
        if event.type==pygame.KEYDOWN:

            # Al presionar ENTER inicia el juego
            if event.key==pygame.K_RETURN:

                return STATE_PLAYING


        # Si no se presiona ENTER mantiene el menú activo
        return STATE_MENU



    # Actualiza la lógica del menú
    def update(self,dt):

        # Aquí se pueden agregar animaciones del menú
        pass



    # Dibuja el menú en pantalla
    def draw(self,surface):

        # Fondo del menú
        surface.fill(BLACK)


        # Texto principal
        title=self.font_title.render(
            "SNAKE ADVENTURE",
            True,
            GREEN
        )


        # Texto secundario
        subtitle=self.font_sub.render(
            "Presiona ENTER para iniciar",
            True,
            WHITE
        )


        # Centra y muestra el título
        surface.blit(
            title,
            (
                SCREEN_WIDTH//2-title.get_width()//2,
                SCREEN_HEIGHT//3
            )
        )


        # Centra y muestra el subtítulo
        surface.blit(
            subtitle,
            (
                SCREEN_WIDTH//2-subtitle.get_width()//2,
                SCREEN_HEIGHT//2
            )
        )