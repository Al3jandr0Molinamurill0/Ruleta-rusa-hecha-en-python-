import random
import time
import sys

def animacion_ruleta():
    """Animación simple de giro"""
    print("🎰 Girando el tambor", end="")
    for _ in range(5):
        time.sleep(0.4)
        print(".", end="")
        sys.stdout.flush()
    print()

def animacion_eliminado(jugador):
    """Animación cuando un jugador pierde"""
    print("\n💥 BANG 💥")
    time.sleep(0.6)
    print(f"❌ El Jugador {jugador} ha sido ELIMINADO")
    time.sleep(0.8)

def animacion_ganador(jugador):
    """Animación del ganador"""
    print("\n🏆 CALCULANDO GANADOR", end="")
    for _ in range(6):
        time.sleep(0.4)
        print("★", end="")
        sys.stdout.flush()
    print(f"\n\n🎉🎉 ¡EL GANADOR ES EL JUGADOR {jugador}! 🎉🎉")

def ruleta_rusa_jugadores(n_jugadores, n_balas):
    if n_jugadores < 2:
        print("❌ Se necesitan al menos 2 jugadores.")
        return

    if n_balas < 1 or n_balas > 6:
        print("❌ El número de balas debe estar entre 1 y 6.")
        return

    def crear_tambor():
        tambor = [0] * 6
        for i in range(n_balas):
            tambor[i] = 1
        random.shuffle(tambor)
        return tambor

    tambor = crear_tambor()
    jugadores = list(range(1, n_jugadores + 1))
    posicion_tambor = 0
    turno = 0

    print("\n🎲 INICIO DEL JUEGO 🎲")
    print(f"👥 Jugadores: {jugadores}")
    print(f"🔫 Balas en el tambor: {n_balas}/6")
    print("-" * 50)

    while len(jugadores) > 1:
        jugador_actual = jugadores[turno]
        print(f"\n🎯 Turno del Jugador {jugador_actual}")
        input("Presiona ENTER para disparar...")

        animacion_ruleta()

        if tambor[posicion_tambor] == 1:
            animacion_eliminado(jugador_actual)
            jugadores.pop(turno)

            if turno >= len(jugadores) and len(jugadores) > 0:
                turno = 0
        else:
            print("✅ *Click* Sobrevivió 😅")
            turno = (turno + 1) % len(jugadores)

        posicion_tambor += 1

        if posicion_tambor >= 6:
            print("\n🔄 Recargando tambor...\n")
            time.sleep(1)
            tambor = crear_tambor()
            posicion_tambor = 0

        print(f"👥 Jugadores restantes: {jugadores}")

    animacion_ganador(jugadores[0])


# PROGRAMA PRINCIPAL
if __name__ == "__main__":
    print("=" * 50)
    print("        RULETA RUSA - PYTHON")
    print("=" * 50)

    jugadores = int(input("👉 Ingresa la cantidad de jugadores: "))
    balas = int(input("👉 Ingresa la cantidad de balas (1 a 6): "))

    ruleta_rusa_jugadores(jugadores, balas)
    print("\nGracias por jugar a la Ruleta Rusa. ¡Hasta la próxima!")