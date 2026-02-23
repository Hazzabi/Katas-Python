# Ejercicio 14. Crea una función que retorne las palabras de una lista que comiencen con una letra en específico. Usa la función filter().
def palabras_con_letra(lista, letra):
    filtradas = list(filter(lambda palabra: palabra.startswith(letra), lista))
    return filtradas
# Prueba
print(palabras_con_letra(["peonia", "loto", "buganbilias", "begonia"], "b")) 