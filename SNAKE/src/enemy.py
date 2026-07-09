# src/enemy.py

import pygame
import random
from constants import *

class BasicEnemy:

    # Constructor del enemigo básico
    def __init__(self):

        # Posición inicial
        self.x=0
        self.y=0

        # Temporizador para controlar el movimiento
        self.timer=0.0

        # Tiempo que espera antes de moverse nuevamente
        self.delay=0.3

    # Genera al enemigo en una posición libre
    def spawn(self,occupied_positions):

        # Busca una casilla vacía para aparecer
        while True:

            x=random.randint(0,GRID_W-1)
            y=random.randint(0,GRID_H-1)

            # Si la posición está libre, aparece allí
            if (x,y) not in occupied_positions:
                self.x=x
                self.y=y
                break

    # Actualiza el movimiento del enemigo
    def update(self,dt,obstacles):

        # Actualiza el temporizador
        self.timer+=dt

        # Se mueve cuando termina el tiempo de espera
        if self.timer>=self.delay:

            self.timer-=self.delay

            # Lista de posibles direcciones
            dirs=[UP,DOWN,LEFT,RIGHT]

            # Mezcla las direcciones para obtener un movimiento aleatorio
            random.shuffle(dirs)

            # Recorre las direcciones hasta encontrar una válida
            for dx,dy in dirs:

                nx=self.x+dx
                ny=self.y+dy

                # Verifica que la nueva posición esté dentro del tablero
                # y que no exista un obstáculo
                if 0<=nx<GRID_W and 0<=ny<GRID_H and (nx,ny) not in obstacles:

                    self.x=nx
                    self.y=ny

                    # Solo realiza un movimiento por actualización
                    break

    # Dibuja al enemigo en la pantalla
    def draw(self,surface):

        rect=pygame.Rect(
            self.x*TILE_SIZE,
            self.y*TILE_SIZE,
            TILE_SIZE,
            TILE_SIZE
        )

        # Dibuja el cuerpo del enemigo
        pygame.draw.rect(surface,PURPLE,rect)

        # Dibuja un borde negro para distinguirlo
        pygame.draw.rect(surface,BLACK,rect,2)