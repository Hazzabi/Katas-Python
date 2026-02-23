# Ejercicio 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.

empleados = [{"nombre": "Juan Perez", "puesto": "Gerente"}]
def buscar_empleado(nombre, empleados):
    for emp in empleados:
        #comparo el nombre del empleado con el nombre proporcionado
        if emp["nombre"] == nombre:
            return emp["puesto"]
    return "No trabaja aquí"
#Prueba
print(buscar_empleado("Juan Perez", empleados))