import random
elementos=["piedra","papel","tijera"]
jugadas={"piedra":{"piedra":0,"papel":0,"tijera":0},
         "papel":{"piedra":0,"papel":0,"tijera":0},
         "tijera":{"piedra":0,"papel":0,"tijera":0},
}

def main():
    ultimo_juego=None
    while True:
        jugada_actual=input("piedra, papel o tijera? ").lower()
        if jugada_actual not in elementos:
            print("Jugada no válida. Intenta de nuevo.")
            continue
        
        computadora=predecir(ultimo_juego)
        ultimo_juego=registrar(jugada_actual,ultimo_juego)
        print(f"La computadora eligió: {computadora}")
        if computadora == jugada_actual:
            print("empate" )
        elif counter(jugada_actual)==computadora:
            print("perdiste")
        else:
            print("ganaste")

def registrar(jugada_actual,ultimo_juego):
    if ultimo_juego!= None:
        jugadas[ultimo_juego][jugada_actual] += 1
    ultimo_juego=jugada_actual
    return ultimo_juego


def predecir(ultimo_juego):
    if ultimo_juego == None: 
        return random.choice(elementos)
    if all(v == 0 for v in jugadas[ultimo_juego].values()):
        return random.choice(elementos)
    siguiente_jugada=max(jugadas[ultimo_juego],key=jugadas[ultimo_juego].get)
    print(jugadas)
    return counter(siguiente_jugada)


def counter(jugada):
    if jugada == "piedra": return "papel"
    if jugada == "papel": return "tijera"
    if jugada == "tijera": return "piedra"
if __name__ == "__main__":
    main()