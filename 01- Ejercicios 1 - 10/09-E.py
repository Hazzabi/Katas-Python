# Ejercicio 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().

def excluir_prohibidas(mascotas):
    prohibidas = ['gato','mapache', 'serpiente', 'perro']
    #filtro las que no esten prohibidas
    permitidas = list(filter(lambda m: m not in prohibidas, mascotas))
    return permitidas
# Prueba
print(excluir_prohibidas(['perro', 'anaconda', 'gato', 'jirafa']))