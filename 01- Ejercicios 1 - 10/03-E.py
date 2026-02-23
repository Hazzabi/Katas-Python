# Ejercicio 3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.

def palabras_con_objetivo(lista_palabras, objetivo):
    #creo una lista vacia para las que oincidan
    resultado = []
    #recorro cada palabra
    for palabra in lista_palabras:
        #si el objetivo esta dentro de la palabra, la agrego
        if objetivo in palabra:
            resultado.append(palabra)
    return resultado
# Prueba
print(palabras_con_objetivo(['casa', 'casita', 'perro'], 'casa'))