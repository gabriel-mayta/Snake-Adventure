# src/level.py

import pygame

from constants import *
from src.snake import Snake
from src.food import FoodManager
from src.world import get_level_data,BIOMES
from src.board import GameBoard
from src.enemy import BasicEnemy
from src.boss import Boss
from src.particles import Particle



class LevelManager:

    # Constructor del administrador de niveles
    def __init__(self,save_manager):

        # Sistema de guardado
        self.save_manager=save_manager


        # Fuentes utilizadas para el HUD y mensajes
        self.font_hud=pygame.font.SysFont(
            "Arial",
            24,
            bold=True
        )

        self.font_title=pygame.font.SysFont(
            "Arial",
            64,
            bold=True
        )

        self.font_sub=pygame.font.SysFont(
            "Arial",
            32
        )


        # Nivel inicial
        self.current_level_id=1


        # Carga el primer nivel
        self.load_level(
            self.current_level_id
        )


        # Lista de partículas activas
        self.particles=[]



    # Carga todos los elementos de un nivel
    def load_level(self,level_id):

        # Obtiene la información del nivel
        self.level_data=get_level_data(level_id)


        # Obtiene la configuración visual del bioma
        self.biome_data=BIOMES[
            self.level_data["biome"]
        ]


        # Reinicia estadísticas del nivel
        self.fruits_eaten=0
        self.target_fruits=self.level_data["target_fruits"]
        self.score=0



        # Crea el tablero con obstáculos
        self.board=GameBoard(
            self.level_data["obstacles"]
        )



        # Crea una nueva serpiente
        self.snake=Snake()



        # Comprueba si el nivel tiene jefe
        self.is_boss_level=self.level_data.get(
            "is_boss",
            False
        )


        # Por defecto no existe jefe
        self.boss=None


        # Crea el jefe si corresponde
        if self.is_boss_level:

            self.boss=Boss(
                self.level_data["boss_hp"]
            )



        # Genera enemigos básicos
        self.enemies=[]


        for _ in range(
            self.level_data["enemies"]
        ):

            enemy=BasicEnemy()


            # Aparece evitando obstáculos y serpiente
            enemy.spawn(
                self.board.obstacles+self.snake.body
            )


            self.enemies.append(enemy)



        # Genera la comida
        self.food=FoodManager()


        self.food.spawn(
            self.board.obstacles+self.snake.body,
            self.is_boss_level
        )



        # Variables de movimiento y estado
        self.move_timer=0.0

        self.move_delay=self.level_data["start_speed"]

        self.state="PLAYING"




    # Controla eventos del teclado
    def handle_event(self,event):

        if event.type==pygame.KEYDOWN:


            # Volver al menú
            if event.key==pygame.K_ESCAPE:

                return STATE_MENU



            # Reiniciar después de perder
            if (
                self.state=="GAME_OVER"
                and event.key==pygame.K_RETURN
            ):

                self.load_level(
                    self.current_level_id
                )



            # Pasar al siguiente nivel
            elif (
                self.state=="VICTORY"
                and event.key==pygame.K_RETURN
            ):

                self.current_level_id+=1


                self.save_manager.unlock_level(
                    self.current_level_id
                )


                self.load_level(
                    self.current_level_id
                )



            # Movimiento de la serpiente
            elif self.state=="PLAYING":

                if event.key==pygame.K_w:

                    self.snake.change_direction(
                        *UP
                    )

                elif event.key==pygame.K_s:

                    self.snake.change_direction(
                        *DOWN
                    )

                elif event.key==pygame.K_a:

                    self.snake.change_direction(
                        *LEFT
                    )

                elif event.key==pygame.K_d:

                    self.snake.change_direction(
                        *RIGHT
                    )


        return STATE_PLAYING




    # Actualiza la lógica del nivel
    def update(self,dt):

        # No actualiza si el nivel terminó
        if self.state!="PLAYING":

            return



        # Actualiza temporizadores de la serpiente
        self.snake.update_timers(
            dt
        )


        # Aumenta el contador de movimiento
        self.move_timer+=dt



        # Actualiza enemigos
        for enemy in self.enemies:

            enemy.update(
                dt,
                self.board.obstacles
            )



        # Actualiza partículas
        for p in self.particles[:]:

            p.update(
                dt
            )


            if p.lifetime<=0:

                self.particles.remove(
                    p
                )



        # Actualiza jefe si existe
        if self.is_boss_level and self.boss:

            head_x,head_y=self.snake.body[0]


            self.boss.update(
                dt,
                head_x,
                head_y,
                self.board.obstacles
            )



        # Movimiento de la serpiente basado en tiempo
        if self.move_timer>=self.move_delay:

            self.move_timer-=self.move_delay


            self.snake.update()



            # Comprueba si la serpiente murió
            if self.snake.dead:

                self.state="GAME_OVER"

                return
                        # Obtiene la posición actual de la cabeza
            head_pos=self.snake.body[0]



            # Colisión con obstáculos
            if head_pos in self.board.obstacles:

                self.state="GAME_OVER"

                return



            # Colisión con enemigos
            for enemy in self.enemies:

                if head_pos==(enemy.x,enemy.y):

                    # Si tiene invencibilidad elimina el enemigo
                    if self.snake.invincible:

                        enemy.spawn(
                            self.board.obstacles+self.snake.body
                        )

                        self.score+=50


                    # Si no tiene protección pierde
                    else:

                        self.state="GAME_OVER"

                        return



            # Colisión con jefe y trampas
            if self.is_boss_level and self.boss:

                if (
                    head_pos==(self.boss.x,self.boss.y)
                    or head_pos in self.boss.hazards
                ):

                    # La invencibilidad evita el daño
                    if not self.snake.invincible:

                        self.state="GAME_OVER"

                        return




            # Comprueba si recogió comida
            if head_pos==self.food.position:


                # Genera partículas al recoger un objeto
                for _ in range(10):

                    self.particles.append(
                        Particle(
                            head_pos[0]*TILE_SIZE,
                            head_pos[1]*TILE_SIZE,
                            RED
                        )
                    )



                # Si es un arma para el jefe
                if self.food.is_weapon:


                    # Reduce vida del jefe
                    self.boss.take_damage()


                    # Aumenta puntaje
                    self.score+=100



                    # Si el jefe murió termina el nivel
                    if self.boss.hp<=0:

                        self.state="VICTORY"



                    # Si sigue vivo genera otra arma
                    else:

                        occupied=(
                            self.board.obstacles
                            +self.snake.body
                            +self.boss.hazards
                        )


                        self.food.spawn(
                            occupied,
                            self.is_boss_level
                        )



                # Si es un power-up
                elif self.food.is_powerup:


                    print(
                        "DEBUG: ¡Has tocado un Powerup!"
                    )


                    # Activa invencibilidad
                    self.snake.activate_powerup()


                    self.score+=20



                    # Genera nueva comida
                    occupied=(
                        self.board.obstacles
                        +self.snake.body
                        +[
                            (e.x,e.y)
                            for e in self.enemies
                        ]
                    )


                    self.food.spawn(
                        occupied,
                        False
                    )



                # Si es comida normal
                else:


                    # Hace crecer a la serpiente
                    self.snake.grow()


                    self.fruits_eaten+=1


                    self.score+=10



                    # Comprueba si completó el objetivo del nivel
                    if (
                        self.fruits_eaten>=self.target_fruits
                        and not self.is_boss_level
                    ):

                        self.state="VICTORY"



                    else:

                        # Busca posiciones ocupadas
                        occupied=(
                            self.board.obstacles
                            +self.snake.body
                            +[
                                (e.x,e.y)
                                for e in self.enemies
                            ]
                        )


                        # Genera nueva comida
                        self.food.spawn(
                            occupied,
                            False
                        )


                        # Aumenta ligeramente la dificultad
                        self.move_delay=max(
                            0.05,
                            self.move_delay-0.002
                        )
        # Dibuja todos los elementos del nivel
    def draw(self,surface):

        # Coloca el fondo dependiendo del bioma actual
        surface.fill(
            self.biome_data["bg_color"]
        )



        # Dibuja las partículas activas
        for p in self.particles:

            p.draw(
                surface
            )



        # Dibuja el tablero y obstáculos
        self.board.draw(
            surface,
            self.level_data["biome"]
        )



        # Dibuja al jefe si existe y no terminó la partida
        if (
            self.is_boss_level
            and self.boss
            and self.state!="VICTORY"
        ):

            self.boss.draw(
                surface
            )



        # Dibuja la comida mientras el nivel está activo
        if self.state!="VICTORY":

            self.food.draw(
                surface
            )



        # Dibuja enemigos
        for enemy in self.enemies:

            enemy.draw(
                surface
            )



        # Dibuja la serpiente
        self.snake.draw(
            surface
        )



        # ---------------- HUD SUPERIOR ----------------


        # Texto del nivel actual y bioma
        level_text=self.font_hud.render(
            f"Nivel {self.current_level_id} - {self.biome_data['name']}",
            True,
            WHITE
        )



        # Si es nivel de jefe muestra su vida
        if self.is_boss_level and self.boss:

            progress_text=self.font_hud.render(
                f"Jefe HP: {self.boss.hp}/{self.boss.max_hp}",
                True,
                RED
            )


        # Si no es jefe muestra progreso de frutas
        else:

            progress_text=self.font_hud.render(
                f"Progreso: {self.fruits_eaten}/{self.target_fruits}",
                True,
                WHITE
            )



        # Texto del puntaje
        score_text=self.font_hud.render(
            f"Puntos: {self.score}",
            True,
            WHITE
        )



        # Muestra información del HUD
        surface.blit(
            level_text,
            (20,10)
        )


        surface.blit(
            progress_text,
            (
                SCREEN_WIDTH//2-progress_text.get_width()//2,
                10
            )
        )


        surface.blit(
            score_text,
            (
                SCREEN_WIDTH-score_text.get_width()-20,
                10
            )
        )



        # ---------------- PANTALLAS FINALES ----------------


        # Comprueba si terminó el nivel o perdió
        if self.state in [
            "GAME_OVER",
            "VICTORY"
        ]:


            # Crea una capa oscura sobre el juego
            overlay=pygame.Surface(
                (
                    SCREEN_WIDTH,
                    SCREEN_HEIGHT
                )
            )


            overlay.set_alpha(
                180
            )


            overlay.fill(
                BLACK
            )


            surface.blit(
                overlay,
                (0,0)
            )



            # Mensaje de derrota
            if self.state=="GAME_OVER":

                title=self.font_title.render(
                    "GAME OVER",
                    True,
                    RED
                )


                sub=self.font_sub.render(
                    "Presiona ENTER para reintentar",
                    True,
                    WHITE
                )



            # Mensaje de victoria
            else:

                title=self.font_title.render(
                    "¡NIVEL COMPLETADO!",
                    True,
                    GREEN
                )


                sub=self.font_sub.render(
                    "Presiona ENTER para el siguiente nivel",
                    True,
                    WHITE
                )



            # Centra el título
            surface.blit(
                title,
                (
                    SCREEN_WIDTH//2-title.get_width()//2,
                    SCREEN_HEIGHT//3
                )
            )



            # Centra el mensaje inferior
            surface.blit(
                sub,
                (
                    SCREEN_WIDTH//2-sub.get_width()//2,
                    SCREEN_HEIGHT//2
                )
            )