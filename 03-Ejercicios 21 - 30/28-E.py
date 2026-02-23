#Ejercicio 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.
def primer_duplicado(lista):
    vistos = []
    # Recorro la lista y voy guardando los elementos vistos en una lista aparte 
    # Si encuentro un elemento que ya he visto, lo devuelvo como el primer duplicado
    for elem in lista:
        if elem in vistos:
            return elem
        vistos.append(elem)
    return None

# Prueba
print(primer_duplicado([1,2,2,3]))