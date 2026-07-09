# src/save.py

import json
from pathlib import Path


class SaveManager:

    # Constructor del administrador de guardado
    def __init__(self,filename="save.json"):

        # Obtiene la ruta del archivo de guardado
        # independientemente del sistema operativo
        self.filepath=Path.cwd()/filename

        # Carga los datos existentes
        self.data=self.load()



    # Carga la partida guardada
    def load(self):

        # Comprueba si existe el archivo de guardado
        if self.filepath.exists():

            try:

                # Abre el archivo en modo lectura
                with open(
                    self.filepath,
                    "r",
                    encoding="utf-8"
                ) as file:

                    # Convierte el JSON en un diccionario
                    return json.load(file)


            # Si ocurre un error crea una partida nueva
            except Exception as e:

                print(
                    f"Error al cargar partida: {e}. Se creará una nueva."
                )


        # Datos iniciales si no existe una partida
        return {
            "highest_level_unlocked":1,
            "high_scores":{},
            "achievements":[]
        }



    # Guarda la información actual de la partida
    def save(self):

        try:

            # Abre el archivo en modo escritura
            with open(
                self.filepath,
                "w",
                encoding="utf-8"
            ) as file:

                # Guarda los datos en formato JSON
                json.dump(
                    self.data,
                    file,
                    indent=4
                )


        # Muestra error si no se puede guardar
        except Exception as e:

            print(
                f"Error al guardar partida: {e}"
            )



    # Desbloquea un nuevo nivel
    def unlock_level(self,level):

        # Solo guarda si el nivel es mayor al máximo desbloqueado
        if level>self.data["highest_level_unlocked"]:

            self.data["highest_level_unlocked"]=level

            self.save()



    # Desbloquea un logro
    def unlock_achievement(self,ach_name):

        # Evita guardar logros repetidos
        if ach_name not in self.data["achievements"]:

            self.data["achievements"].append(ach_name)

            self.save()

            print(
                f"¡Logro desbloqueado: {ach_name}!"
            )