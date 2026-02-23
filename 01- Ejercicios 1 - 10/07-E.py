# Ejercicio 7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().

lista_tuplas = [(1,5), (4,4)]
#uso map para unir cada tupla como un string
strings = list(map(lambda t: str(t[0]) + str(t[1]), lista_tuplas))

# Prueba
print(strings)