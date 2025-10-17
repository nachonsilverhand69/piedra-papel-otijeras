import random

print("hola gemelo bienvenido a mi juego mi bro")
print("escribi salir para salir del juego perra")

opciones = ["piedra", "papel", "tijeras"]

puntaje_jugador = 0
puntaje_computadora = 0

while True:
    jugador = input("Elige piedra, papel o tijeras: ").lower()
    

    if jugador == "salir":
        print("porque cierras mi juego mi bro")
        break
    if jugador not in opciones:
        print("invalido")
        continue
    
    computadora = random.choice(opciones)
    print(f"el botacho eligio: {computadora}")

    if jugador == computadora:
        print("emptae mi bro")

    elif (jugador == "piedra" and computadora == "tijeras") or \
         (jugador == "papel" and computadora == "piedra") or \
         (jugador == "tijeras" and computadora == "papel"):
        print("ganaste mi bro")
        puntaje_jugador = puntaje_jugador + 1

    else:
        print("perdiste mi bro loser")
        puntaje_computadora = puntaje_computadora + 1
    
    print(puntaje_jugador, puntaje_computadora)
    if puntaje_computadora == 3:
        print("la comptuadora es el campeon mi bro..")
        puntaje_jugador = 0
        puntaje_computadora = 0
    if puntaje_jugador == 3:
        print("eres el campeon mi bro..")
        puntaje_jugador = 0
        puntaje_computadora = 0

    print("-" * 30)
        

