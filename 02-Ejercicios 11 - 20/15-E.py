# Ejercicio 15. Crea una función lambda que sume 3 a cada número de una lista dada

# La función lambda toma una lista como argumento y devuelve una nueva lista donde cada elemento es el 
# resultado de sumar 3 al elemento de la lista original.
suma_tres = lambda lista: [x + 3 for x in lista] 
# Prueba
print(suma_tres([3, 5, 8, 20]))