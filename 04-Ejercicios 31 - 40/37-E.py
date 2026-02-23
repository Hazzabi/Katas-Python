#Ejercicio 37. Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.
hora = int(input("Ingresa hora (0-23): "))
#valido si es de día, tarde o noche
if 6 <= hora < 12:
    print("Día")
elif 12 <= hora < 18:
    print("Tarde")
else:
    print("Noche")
