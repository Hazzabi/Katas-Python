# Ejercico 11: Escribe un programa que solicite al usuario una cadena de texto y luego imprima la cantidad de palabras que contiene esa cadena.
try:
    edad = int(input('Ingresa tu edad: '))
    # verificar y dar error si la edad sale de los limites
    if edad <= 0 or edad >= 120:
        raise ValueError('Edad fuera del rango permitido (0-120).')
    print(f'Tu edad es: {edad}')
except ValueError:
    print('Error: Por favor, ingresa un número entero válido para la edad.')