# Ejercicio 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista. 
# Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.

def buscar_nombre():
    # Pido la lista de nombres al usuario
    nombres_str = input("Ingresa nombres separados por una coma: ")
    nombres = nombres_str.split(",")
    # Pido el nombre a buscar al usuario
    buscar = input("Nombre a buscar: ")
    if buscar in nombres:
        print("Encontrado")
    else:
        raise ValueError("No encontrado")
# Llamo a la función y manejo si hay error
try:
    buscar_nombre()
except ValueError as e:
    print(e)