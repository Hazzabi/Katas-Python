# Ejercicio 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados.
def contar_letras(texto):
    #quito los espacios del texto
    texto_sin_espacios = texto.replace(" ", "")
    #Creo un diccionario vacio
    frecuencias = {} #Y recorro cada letra del texto
    for letra in texto_sin_espacios:
        #Si la letra ya esta en el diccionario sumo 1
        if letra in frecuencias:
            frecuencias[letra] += 1
        #Y si no, la agrego con 1
        else:
            frecuencias[letra] = 1
    return frecuencias
#Prueba
print(contar_letras("hola mundo"))