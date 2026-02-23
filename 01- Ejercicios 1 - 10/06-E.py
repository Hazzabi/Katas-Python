# Ejercicio 6. Escribe una función que calcule el factorial de un número de manera recursiva.
def factorial(n):
    #en caso si es 0 o 1, el factorial es 1
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

#Prueba
print(factorial(5))