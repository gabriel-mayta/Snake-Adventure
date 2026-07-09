# src/board.py

import pygame
import random
from constants import *

class GameBoard:

    # Constructor del tablero
    def __init__(self,num_obstacles):
        self.obstacles=[]
        self._generate_obstacles(num_obstacles)

    # Genera los obstáculos del mapa
    def _generate_obstacles(self,count):
        # Zona segura donde aparece la serpiente
        # Se evita colocar obstáculos para no perder al iniciar
        safe_zone=[
            (GRID_W//2,GRID_H//2),
            (GRID_W//2-1,GRID_H//2),
            (GRID_W//2-2,GRID_H//2),
            (GRID_W//2+1,GRID_H//2),
            (GRID_W//2,GRID_H//2-1),
            (GRID_W//2,GRID_H//2+1)
        ]

        # Genera obstáculos hasta completar la cantidad solicitada
        while len(self.obstacles)<count:

            # Posición aleatoria dentro del tablero
            x=random.randint(0,GRID_W-1)
            y=random.randint(0,GRID_H-1)
            pos=(x,y)

            # Solo agrega el obstáculo si no está en la zona segura
            # y si no existe otro obstáculo en esa posición
            if pos not in safe_zone and pos not in self.obstacles:
                self.obstacles.append(pos)

    # Dibuja todos los obstáculos del mapa
    def draw(self,surface,biome_name):

        # Color por defecto (Bosque o Desierto)
        color=BROWN

        # Cambia el color dependiendo del bioma actual
        if biome_name=="NIEVE":
            color=(100,150,255)     # Hielo

        elif biome_name=="VOLCAN":
            color=(80,20,20)        # Roca volcánica

        # Dibuja cada obstáculo
        for obs in self.obstacles:

            rect=pygame.Rect(
                obs[0]*TILE_SIZE,
                obs[1]*TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE
            )

            # Dibuja el cuerpo del obstáculo
            pygame.draw.rect(surface,color,rect)

            # Dibuja un borde negro para resaltarlo
            pygame.draw.rect(surface,BLACK,rect,2)