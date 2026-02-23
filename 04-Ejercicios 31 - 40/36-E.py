# Ejercicio 36. Crea una función llamada procesar_texto

def contar_palabras(texto):
    palabras = texto.split()
    dic = {}
    for p in palabras:
        if p in dic:
            dic[p] += 1
        else:
            dic[p] = 1
    return dic

def reemplazar_palabras(texto, original, nueva):
    return texto.replace(original, nueva)
# Eliminar una palabra del texto
def eliminar_palabra(texto, palabra):
    palabras = texto.split()
    nuevas = []
    for p in palabras:
        if p != palabra:
            nuevas.append(p)
    return " ".join(nuevas)
#funcion principal que procesa el texto segun la opcion dada
def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        return eliminar_palabra(texto, args[0])
    else:
        return "Opción inválida"

# Prueba
#con el texto "hola hola mundo", cuento cuantas veces aparece cada palabra
print(procesar_texto("hola hola mundo", "contar"))
#con el mismo texto, reemplazo "hola" por "adios"
print(procesar_texto("hola mundo", "reemplazar", "hola", "adios"))
#con el mismo texto, elimino "hola"
print(procesar_texto("hola mundo", "eliminar", "hola"))