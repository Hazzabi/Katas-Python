# Ejercicio 23. Concatena una lista de palabras. Usa la función reduce().
from functools import reduce
# concateno una lista de palabras
concat = reduce(lambda x, y: x + " " + y, ["Stray", "Kids", "everywhere", "all", "around", "the", "world"])
print(concat)