# src/snake.py

import pygame
from constants import *


class Snake:

    # Constructor de la serpiente
    def __init__(self):

        # Posición inicial en el centro del tablero
        start_x=GRID_W//2
        start_y=GRID_H//2

        # Cuerpo inicial con 3 segmentos
        self.body=[
            (start_x,start_y),
            (start_x-1,start_y),
            (start_x-2,start_y)
        ]


        # Dirección inicial
        self.direction=RIGHT

        # Próxima dirección que tomará
        self.next_direction=RIGHT


        # Controla si debe crecer después de comer
        self.grow_pending=False

        # Indica si la serpiente murió
        self.dead=False



        # Variables del power-up de invencibilidad
        self.invincible=False

        # Tiempo restante de invencibilidad
        self.invincible_timer=0.0



    # Cambia la dirección evitando giros de 180 grados
    def change_direction(self,dir_x,dir_y):

        # Evita que pueda ir directamente en sentido contrario
        if (dir_x*-1,dir_y*-1)!=self.direction:

            self.next_direction=(dir_x,dir_y)



    # Actualiza los temporizadores de efectos especiales
    def update_timers(self,dt):

        # Reduce el tiempo de invencibilidad
        if self.invincible:

            self.invincible_timer-=dt

            # Desactiva el poder cuando termina el tiempo
            if self.invincible_timer<=0:

                self.invincible=False



    # Activa el power-up de invencibilidad
    def activate_powerup(self):

        self.invincible=True

        # Duración del efecto en segundos
        self.invincible_timer=5.0



    # Actualiza el movimiento de la serpiente
    def update(self):

        # No hace nada si la serpiente está muerta
        if self.dead:

            return


        # Aplica la nueva dirección
        self.direction=self.next_direction


        # Obtiene la posición de la cabeza
        head_x,head_y=self.body[0]

        dir_x,dir_y=self.direction


        # Calcula la nueva posición de la cabeza
        new_head=(
            head_x+dir_x,
            head_y+dir_y
        )



        # Comprueba colisión con las paredes
        if (
            new_head[0]<0
            or new_head[0]>=GRID_W
            or new_head[1]<0
            or new_head[1]>=GRID_H
        ):

            self.dead=True

            return



        # Comprueba colisión consigo misma
        if new_head in self.body:

            self.dead=True

            return



        # Agrega la nueva cabeza al inicio del cuerpo
        self.body.insert(
            0,
            new_head
        )


        # Si debe crecer conserva la cola
        if self.grow_pending:

            self.grow_pending=False


        # Si no crece elimina el último segmento
        else:

            self.body.pop()



    # Marca que la serpiente debe crecer
    def grow(self):

        self.grow_pending=True



    # Dibuja la serpiente en pantalla
    def draw(self,surface):

        # Recorre cada segmento del cuerpo
        for index,segment in enumerate(self.body):

            # Convierte la posición de la cuadrícula a píxeles
            x=segment[0]*TILE_SIZE
            y=segment[1]*TILE_SIZE


            # Crea el rectángulo del segmento
            rect=pygame.Rect(
                x+2,
                y+2,
                TILE_SIZE-4,
                TILE_SIZE-4
            )


            # Cambia el color si tiene invencibilidad
            # La cabeza tiene un color diferente al cuerpo
            if self.invincible:

                color=YELLOW

            elif index==0:

                color=BLUE

            else:

                color=GREEN



            # Dibuja el segmento con bordes redondeados
            pygame.draw.rect(
                surface,
                color,
                rect,
                border_radius=10
            )



            # Dibuja los ojos solamente en la cabeza
            if index==0:

                eye_color=WHITE


                # Ojo izquierdo
                pygame.draw.circle(
                    surface,
                    eye_color,
                    (x+10,y+10),
                    5
                )


                # Ojo derecho
                pygame.draw.circle(
                    surface,
                    eye_color,
                    (x+30,y+10),
                    5
                )


                # Pupila izquierda
                pygame.draw.circle(
                    surface,
                    BLACK,
                    (x+10,y+10),
                    2
                )


                # Pupila derecha
                pygame.draw.circle(
                    surface,
                    BLACK,
                    (x+30,y+10),
                    2
                )