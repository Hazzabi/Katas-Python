# Ejercicio 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map().

numeros =[1, 2, 3, 4, 22, 40, 5]
#Uso map con una funcion lambda para doblar
dobles = list(map(lambda x: x * 2, numeros))
#Prueba
print(dobles)