# Ejercicio 27. Crea una función que calcule el promedio de una lista de números.
def promedio_lista(lista):
    # verifico si la lista no está vacía para evitar división por cero
    suma = 0
    for num in lista:
        #sumo cada numero de la lista a la variable suma
        suma += num
    return suma / len(lista) if lista else 0
#Prueba
print(promedio_lista([1,8,3]))