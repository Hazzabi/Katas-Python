# Ejercicio 30. Crea una función que determine si dos palabras son anagramas, 
# es decir, si están formadas por las mismas letras pero en diferente orden.
def son_anagramas(palabra1, palabra2):
    #ordeno las letras de cada palabra y las comparo
    if sorted(palabra1) == sorted(palabra2):
        return True
    else:
        return False
# Prueba
print(son_anagramas("gota", "toga"))  
print(son_anagramas("hola", "adios"))  