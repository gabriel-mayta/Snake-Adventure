# game.py


import pygame
import sys

from constants import *

from src.save import SaveManager
from src.menu import MainMenu
from src.level import LevelManager



class GameEngine:

    # Constructor del motor principal del juego
    def __init__(self):

        # Inicializa todos los módulos de pygame
        pygame.init()


        # Crea la ventana del juego
        self.screen=pygame.display.set_mode(
            (
                SCREEN_WIDTH,
                SCREEN_HEIGHT
            )
        )


        # Título de la ventana
        pygame.display.set_caption(
            "Snake Adventure"
        )


        # Reloj para controlar los FPS
        self.clock=pygame.time.Clock()



        # Sistema de guardado
        self.save_manager=SaveManager()


        # Control principal del bucle del juego
        self.running=True



        # Estado inicial del juego
        self.state=STATE_MENU



        # Máquina de estados del juego (FSM)
        # Cada estado tiene su propio controlador
        self.states={

            STATE_MENU:MainMenu(),

            # Se envía el gestor de guardado al nivel
            STATE_PLAYING:LevelManager(self.save_manager)
        }



    # Bucle principal del juego
    def run(self):

        while self.running:


            # Delta time:
            # Tiempo transcurrido entre frames en segundos
            # Permite que el movimiento sea independiente de los FPS
            dt=self.clock.tick(FPS)/1000.0



            # Procesa eventos del teclado y ventana
            self.handle_events()


            # Actualiza la lógica del estado actual
            self.update(dt)


            # Dibuja los elementos del estado actual
            self.draw()



        # Cierra el juego correctamente
        self.quit()



    # Captura eventos globales del juego
    def handle_events(self):

        for event in pygame.event.get():


            # Si se cierra la ventana termina el juego
            if event.type==pygame.QUIT:

                self.running=False



            else:

                # Envía el evento al estado actual
                # y comprueba si debe cambiar de pantalla
                new_state=self.states[self.state].handle_event(event)


                if new_state!=self.state:

                    self.change_state(new_state)



    # Cambia entre los diferentes estados del juego
    def change_state(self,new_state):

        # Solo cambia si el estado existe
        if new_state in self.states:

            self.state=new_state



    # Actualiza la lógica del estado actual
    def update(self,dt):

        self.states[self.state].update(dt)



    # Dibuja el estado actual en pantalla
    def draw(self):

        # Dibuja utilizando el controlador correspondiente
        self.states[self.state].draw(
            self.screen
        )


        # Actualiza la pantalla
        pygame.display.flip()



    # Cierra todos los procesos del juego
    def quit(self):

        pygame.quit()

        sys.exit()