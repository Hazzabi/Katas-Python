# Ejercicio 10. Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.

class ListaVaciaError(Exception):
    pass
# hago la funcion para el promedio
def promedio(lista):
    if not lista:
        #manejo de error
        raise ListaVaciaError("La lista está vacía")
    suma = 0
    for num in lista:
        suma += num
    return suma / len(lista)

try:
    # Se pone lista de numeros para sacar promedio
    print(promedio([4,6,57,2]))
except ListaVaciaError as e:
    print(e)