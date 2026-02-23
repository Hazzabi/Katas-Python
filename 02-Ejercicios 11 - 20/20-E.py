# Ejercicio 20. Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int. Usa la función filter().
mixta = [1, "g", 2, "b"]
solo_int = list(filter(lambda x: type(x) == int, mixta))
print(solo_int)