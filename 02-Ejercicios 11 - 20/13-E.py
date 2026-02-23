# Ejercicio 13. Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. 
# Las letras no pueden estar repetidas. Usa la función map().frase = "Esta es una frase de ejemplo"
caracteres = 'abcdwef'
# primero hago set para no repetir los caracteres, luego con map hago la tupla con mayuscula y minuscula
unicos = set(caracteres)
tuplas = list(map(lambda c: (c.upper(), c.lower()), unicos))
# Prueba
print(tuplas)