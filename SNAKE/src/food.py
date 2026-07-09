# src/food.py

import pygame
import random
from constants import *

class FoodManager:

    # Constructor del administrador de comida
    def __init__(self):

        # Posición inicial de la comida
        self.position=(0,0)

        # Indica si la comida es un objeto especial
        self.is_powerup=False

        # Indica si la comida funciona como arma contra el jefe
        self.is_weapon=False

    # Genera una nueva comida en una posición libre
    def spawn(self,occupied_positions,is_boss_level=False):

        # Si es un nivel de jefe, la comida será un arma
        self.is_weapon=is_boss_level

        # Busca una posición disponible
        while True:

            x=random.randint(0,GRID_W-1)
            y=random.randint(0,GRID_H-1)

            # Comprueba que no esté ocupada
            if (x,y) not in occupied_positions:

                self.position=(x,y)

                # En niveles de jefe no genera power-ups
                if self.is_weapon:
                    self.is_powerup=False

                else:
                    # Existe un 20% de probabilidad de generar un power-up
                    self.is_powerup=random.random()<0.20

                    if self.is_powerup:
                        print("¡DEBUG: Powerup generado en",self.position)

                break

    # Dibuja la comida en el tablero
    def draw(self,surface):

        # Calcula la posición en píxeles
        x=self.position[0]*TILE_SIZE
        y=self.position[1]*TILE_SIZE

        # Crea un pequeño margen para que no ocupe todo el bloque
        offset=4

        rect=pygame.Rect(
            x+offset,
            y+offset,
            TILE_SIZE-offset*2,
            TILE_SIZE-offset*2
        )

        # Determina el color dependiendo del tipo de comida
        if self.is_weapon:

            # Arma para atacar al jefe
            color=CYAN

        elif self.is_powerup:

            # Mejora especial
            color=YELLOW

        else:

            # Comida normal
            color=RED

        # Dibuja la comida
        pygame.draw.rect(surface,color,rect)