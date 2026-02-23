# Ejercicio 22. Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce().
from functools import reduce
# obtengo el producto total de los valores en una lista
producto = reduce(lambda x, y: x * y, [1,2,3,4])
print(producto)