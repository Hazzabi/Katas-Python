# Ejercicio 5. Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.

def calcular_media(lista_numeros, nota_aprobado=5):
    #si la lista esta vacia, devuelvo 0 y suspenso
    if not lista_numeros:
        return(0, 'suspenso')
    #calculo la suma
    suma = 0
    for num in lista_numeros:
        suma += num
    #media es suma dividida por cantidad
    media = suma / len(lista_numeros)
    #se chequea si aprueba
    if media >= nota_aprobado:
        estado= 'aprobado'
    else:
        estado = 'suspenso'
    return (media, estado)

# Prueba
print(calcular_media([6,10,10,5,9]))