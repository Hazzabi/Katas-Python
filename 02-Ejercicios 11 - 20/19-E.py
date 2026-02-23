# 19 Ejercicio. Crea una función lambda que filtre los números impares de una lista dada.

impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))
print(impares([1,2,3,4,5,10,20,33,35,40,45,50]))