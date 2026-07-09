# src/particles.py

import pygame
import random


class Particle:

    # Constructor de una partícula
    def __init__(self,x,y,color):

        # Posición inicial de la partícula
        self.x=x
        self.y=y

        # Color de la partícula
        self.color=color

        # Tamaño aleatorio para darle variedad visual
        self.size=random.randint(4,8)

        # Tiempo de vida en segundos
        self.lifetime=1.0

        # Velocidad aleatoria en cada eje
        self.vel_x=random.uniform(-2,2)
        self.vel_y=random.uniform(-2,2)



    # Actualiza el movimiento y tiempo de vida
    def update(self,dt):

        # Mueve la partícula según su velocidad
        self.x+=self.vel_x
        self.y+=self.vel_y

        # Reduce el tiempo restante
        self.lifetime-=dt



    # Dibuja la partícula en pantalla
    def draw(self,surface):

        # Solo dibuja si todavía existe
        if self.lifetime>0:

            # Calcula la transparencia según su vida restante
            alpha=int(255*self.lifetime)

            # Aplica el efecto de desvanecimiento
            surface.set_alpha(alpha)

            # Dibuja la partícula como un pequeño cuadrado
            pygame.draw.rect(
                surface,
                self.color,
                (
                    self.x,
                    self.y,
                    self.size,
                    self.size
                )
            )

            # Restablece la transparencia para otros objetos
            surface.set_alpha(255)