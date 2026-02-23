#Ejercicio 33.Crea una función lambda que sume elementos correspondientes de dos listas dadas.

suma_listas = lambda l1, l2: [a + b for a, b in zip(l1, l2)]
#Prueba 
print(suma_listas([1,2], [3,4]))