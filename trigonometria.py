import math
import pyttsx3

engine = pyttsx3.init()

print("=== Calculadora Geométrica Completa ===")
engine.say("Calculadora Geométrica Completa")
engine.runAndWait()

print("Ingrese la coordenada x1:")
engine.say("Ingrese la coordenada x1")
engine.runAndWait()
x1 = float(input("x1: "))

print("Ingrese la coordenada y1:")
engine.say("Ingrese la coordenada y1")
engine.runAndWait()
y1 = float(input("y1: "))

print("Ingrese la coordenada x2:")
engine.say("Ingrese la coordenada x2")
engine.runAndWait()
x2 = float(input("x2: "))

print("Ingrese la coordenada y2:")
engine.say("Ingrese la coordenada y2")
engine.runAndWait()
y2 = float(input("y2: "))

distancia = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

punto_medio_x = (x1 + x2) / 2
punto_medio_y = (y1 + y2) / 2

if x2 - x1 != 0:
    pendiente = (y2 - y1) / (x2 - x1)
else:
    pendiente = None  # Evitar división por cero

if pendiente is not None:
        b = y1 - pendiente * x1
        ecuacion = f"y = {pendiente:.2f}x + {b:.2f}"
else:
    ecuacion = "Recta vertical (pendiente indefinida)"

print("\n--- Resultados ---")
print(f"Distancia entre los puntos: {distancia:.2f}")
engine.say(f"Distancia entre los puntos {distancia:.2f}")

print(f"Punto medio: ({punto_medio_x:.2f}, {punto_medio_y:.2f})")
engine.say(f"Punto medio {punto_medio_x:.2f}, {punto_medio_y:.2f}")

if pendiente is not None:
    print(f"Pendiente: {pendiente:.2f}")
    engine.say(f"Pendiente {pendiente:.2f}")
else:
    print("Pendiente: Indefinida")
    engine.say("Pendiente indefinida")

print(f"Ecuación de la recta: {ecuacion}")
engine.say(f"Ecuación de la recta {ecuacion}")

engine.say("Fin del programa")
engine.runAndWait()

print("\n=== Fin del programa ===")
