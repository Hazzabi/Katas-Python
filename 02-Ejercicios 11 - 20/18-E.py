# Ejercicio 18. Escribe un programa en Python que cree una lista de diccionarios con 
# información de estudiantes (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90.
estudiantes = [
    {"nombre": "Juan", "edad": 20, "calificación": 85},
    {"nombre": "María", "edad": 22, "calificación": 92},
    {"nombre": "Pedro", "edad": 19, "calificación": 88},
    {"nombre": "Ana", "edad": 21, "calificación": 95}
]
aprobados = list(filter(lambda estudiante: estudiante["calificación"] >= 90, estudiantes))
print("Estudiantes con calificación mayor o igual a 90:", aprobados)