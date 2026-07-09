# constants.py


# Configuración de la ventana principal del juego
SCREEN_WIDTH=800
SCREEN_HEIGHT=600

# Cantidad de cuadros por segundo
FPS=60

# Tamaño de cada bloque de la cuadrícula
# El mapa tendrá 20 columnas y 15 filas
TILE_SIZE=40



# Colores básicos en formato RGB

BLACK=(0,0,0)
WHITE=(255,255,255)

# Color de la serpiente
GREEN=(0,255,0)

# Verde oscuro para otros elementos
DARK_GREEN=(0,150,0)

# Color de enemigos y elementos de daño
RED=(255,50,50)

# Color de la cabeza de la serpiente
BLUE=(50,150,255)

# Color de obstáculos
GRAY=(100,100,100)

# Color de enemigos
PURPLE=(150,0,150)

# Color de power-ups
YELLOW=(255,215,0)

# Color de comida especial contra el jefe
CYAN=(0,255,255)

# Color de trampas o fuego del jefe
ORANGE=(255,140,0)

# Color de obstáculos del mapa
BROWN=(139,69,19)



# Estados principales del juego (FSM)
# Sirven para controlar las diferentes pantallas

STATE_MENU="MENU"

STATE_PLAYING="PLAYING"

STATE_PAUSED="PAUSED"

STATE_GAME_OVER="GAME_OVER"



# Configuración del tamaño del tablero

# Cantidad de columnas
GRID_W=SCREEN_WIDTH//TILE_SIZE

# Cantidad de filas
GRID_H=SCREEN_HEIGHT//TILE_SIZE



# Direcciones de movimiento
# Representadas como vectores (x,y)

UP=(0,-1)

DOWN=(0,1)

LEFT=(-1,0)

RIGHT=(1,0)