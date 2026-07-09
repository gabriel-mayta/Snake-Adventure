# main.py


from game import GameEngine



# Punto de entrada principal del programa
if __name__=="__main__":

    # Crea una instancia del motor del juego
    engine=GameEngine()


    # Inicia el bucle principal del juego
    engine.run()