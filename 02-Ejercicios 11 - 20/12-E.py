# Ejercicio 12. Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra. Usa la función map().
frase = "Esta es una frase de ejemplo"
palabras = frase.split() # divido en palabras
# aplico la función a cada palabra
longitudes = list(map(lambda p: len(p),palabras)) 
# Prueba
print(longitudes)