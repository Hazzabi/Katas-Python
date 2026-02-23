# Ejercicio 8. Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.

try:
    #Pido dos numeros
    num1 = float(input('Ingresa el primer numero: '))
    num2 = float(input('Ingresa el segundo numero: '))
    # Intento dividir
    resultado = num1 / num2
    print('Division exitosa:', resultado)
    #Output por si no se ingresan numeros float o 0
except ValueError:
    print("Error: No ingresaste números válidos.")
except ZeroDivisionError:
    print("Error: No se puede dividir por cero.")
finally:
    print("Programa terminado.")