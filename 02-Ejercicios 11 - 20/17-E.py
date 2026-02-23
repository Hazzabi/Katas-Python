# Ejercicio 17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce().
from functools import reduce
def digitos_a_numero(digitos):
    numero = reduce(lambda x, y: x * 10 + y, digitos)
    return numero
# Prueba
print(digitos_a_numero([5, 7, 2])) 