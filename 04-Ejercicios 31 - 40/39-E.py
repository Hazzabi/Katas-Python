# Ejercicio 39. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).
import math
#para un rectangulo, datos seria (base, altura)
#para un triangulo, datos seria (base, altura)
#para un circulo, datos seria (radio)
def area_figura(figura, datos):
    # Calculo el area de la figura según el tipo y los datos
    if figura == "rectangulo":
        return datos[0] * datos[1]
    elif figura == "circulo":
        return math.pi * datos[0] ** 2
    elif figura == "triangulo":
        return (datos[0] * datos[1]) / 2
    else:
        return "Figura inválida"

# Prueba
print(area_figura("rectangulo", (2,3)))
print(area_figura("circulo", (5,)))
print(area_figura("triangulo", (4,6)))