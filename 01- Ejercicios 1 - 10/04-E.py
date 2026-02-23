# Ejercicio 4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map().

lista1 = [30, 87, 33]
lista2 = [5, 10, 15]
#Uso map para restar elemento a elemento
diferencias = list(map(lambda x, y: x - y, lista1, lista2))

#Prueba
print(diferencias)