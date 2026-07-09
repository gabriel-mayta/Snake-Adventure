# src/boss.py

import pygame
from constants import *

class Boss:

    # Constructor del jefe
    def __init__(self,max_hp):

        # Posición inicial del jefe
        self.x=GRID_W//2
        self.y=2

        # Vida máxima y vida actual
        self.max_hp=max_hp
        self.hp=max_hp

        # Temporizador para controlar la velocidad de movimiento
        self.timer=0.0
        self.delay=0.35

        # Lista de trampas que deja el jefe
        self.hazards=[]

        # Cuenta los movimientos realizados
        self.step_counter=0

    # Actualiza el comportamiento del jefe
    def update(self,dt,target_x,target_y,board_obstacles):

        # Si el jefe tiene menos de la mitad de vida
        # entra en fase de rabia y aumenta su velocidad
        speed_modifier=0.15 if self.hp<=(self.max_hp/2) else 0.0
        current_delay=max(0.15,self.delay-speed_modifier)

        # Actualiza el temporizador
        self.timer+=dt

        # Mueve al jefe cuando se cumple el tiempo de espera
        if self.timer>=current_delay:

            self.timer-=current_delay
            self.step_counter+=1

            # Coloca trampas con mayor frecuencia
            # cuando está en fase de rabia
            trap_frequency=2 if self.hp<=(self.max_hp/2) else 4

            if self.step_counter%trap_frequency==0:

                self.hazards.append((self.x,self.y))

                # Limita la cantidad de trampas en pantalla
                if len(self.hazards)>8:
                    self.hazards.pop(0)

            # IA básica de persecución
            dx=target_x-self.x
            dy=target_y-self.y

            # Se mueve en el eje donde la distancia es mayor
            if abs(dx)>abs(dy):
                self.x+=1 if dx>0 else -1

            else:
                self.y+=1 if dy>0 else -1

    # Reduce la vida del jefe
    def take_damage(self):
        self.hp-=1

    # Dibuja al jefe y sus elementos
    def draw(self,surface):

        # Dibuja las trampas que deja el jefe
        for hx,hy in self.hazards:

            rect=pygame.Rect(
                hx*TILE_SIZE,
                hy*TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE
            )

            pygame.draw.rect(surface,ORANGE,rect)
            pygame.draw.rect(surface,RED,rect,2)

        # Dibuja el cuerpo del jefe
        boss_rect=pygame.Rect(
            self.x*TILE_SIZE-2,
            self.y*TILE_SIZE-2,
            TILE_SIZE+4,
            TILE_SIZE+4
        )

        pygame.draw.rect(surface,RED,boss_rect)
        pygame.draw.rect(surface,BLACK,boss_rect,2)

        # Calcula la posición de la barra de vida
        bar_w=TILE_SIZE*2
        bar_h=6

        bar_x=(self.x*TILE_SIZE)-(bar_w//2)+(TILE_SIZE//2)
        bar_y=self.y*TILE_SIZE-12

        # Porcentaje de vida restante
        health_pct=max(0,self.hp/self.max_hp)

        # Dibuja el borde de la barra
        pygame.draw.rect(
            surface,
            BLACK,
            (bar_x-1,bar_y-1,bar_w+2,bar_h+2)
        )

        # Dibuja el fondo de la barra
        pygame.draw.rect(
            surface,
            RED,
            (bar_x,bar_y,bar_w,bar_h)
        )

        # Dibuja la vida restante
        pygame.draw.rect(
            surface,
            GREEN,
            (bar_x,bar_y,bar_w*health_pct,bar_h)
        )