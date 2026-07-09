# src/world.py

from constants import *


# Información visual de cada bioma del juego
BIOMES={

    # Bosque inicial
    "BOSQUE":{
        "bg_color":(34,139,34),
        "name":"Bosque Verde"
    },


    # Zona desértica
    "DESIERTO":{
        "bg_color":(210,180,140),
        "name":"Desierto Árido"
    },


    # Zona de nieve
    "NIEVE":{
        "bg_color":(176,224,230),
        "name":"Cumbre Nevada"
    },


    # Zona final con jefe
    "VOLCAN":{
        "bg_color":(139,0,0),
        "name":"Volcán Activo"
    }
}



# Lista de niveles disponibles en la campaña
# Cada nivel contiene su dificultad y características
CAMPAIGN_LEVELS=[

    {
        "id":1,
        "biome":"BOSQUE",
        "target_fruits":4,
        "start_speed":0.15,
        "obstacles":0,
        "enemies":0,
        "is_boss":False
    },


    {
        "id":2,
        "biome":"BOSQUE",
        "target_fruits":5,
        "start_speed":0.14,
        "obstacles":5,
        "enemies":0,
        "is_boss":False
    },


    {
        "id":3,
        "biome":"DESIERTO",
        "target_fruits":6,
        "start_speed":0.13,
        "obstacles":8,
        "enemies":1,
        "is_boss":False
    },


    {
        "id":4,
        "biome":"NIEVE",
        "target_fruits":7,
        "start_speed":0.12,
        "obstacles":12,
        "enemies":1,
        "is_boss":False
    },


    {
        "id":5,
        "biome":"VOLCAN",
        "target_fruits":0,
        "start_speed":0.10,
        "obstacles":0,
        "enemies":0,
        "is_boss":True,

        # Vida del jefe final
        "boss_hp":5
    }

]



# Obtiene la información de un nivel específico
def get_level_data(level_id):

    # Busca el nivel solicitado dentro de la campaña
    for level in CAMPAIGN_LEVELS:

        if level["id"]==level_id:

            return level


    # Si el nivel no existe devuelve el último nivel disponible
    return CAMPAIGN_LEVELS[-1]