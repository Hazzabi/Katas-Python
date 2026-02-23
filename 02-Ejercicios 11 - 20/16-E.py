# Ejercicio 16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter().
def palabras_largas(texto, n):
    palabras = texto.split()
    largas = list(filter(lambda p: len(p) > n, palabras))
    return largas
# Pruebas
print(palabras_largas("overflow and overcome of feelings", 4))