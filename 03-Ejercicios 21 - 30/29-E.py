#Ejercicio 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los 
#caracteres con el carácter '#' excepto los últimos cuatro.
def enmascarar_variable(texto):
    #convierto la variable a cadena de texto
    texto_str = str(texto)
    # si la longitud del texto es menor o igual a 4, no se enmascara
    if len(texto_str) <= 4:
        return texto_str
    # enmascaro todos los caracteres excepto los últimos cuatro
    enmascarado = '#' * (len(texto_str) - 4) + texto_str[-4:]
    return enmascarado
#Prueba
print(enmascarar_variable("12345678"))