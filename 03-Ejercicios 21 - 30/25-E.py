#Ejercicio 25. Crea una función que cuente el número de caracteres en una cadena de texto dada.
def contar_caracteres(texto):
    contador = 0
    for caracter in texto:
        contador += 1
    return contador
#Prueba
print(contar_caracteres("Hola, ¿cómo estás?")) 