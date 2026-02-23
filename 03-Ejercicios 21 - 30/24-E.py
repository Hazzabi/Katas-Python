#Ejercicio 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce().
from functools import reduce
#calculo la diferencia total de los valores de la lista
diferencia = reduce(lambda x, y: x - y, [10,3,2]) 
print(diferencia)