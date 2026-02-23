# Ejercicio 38. Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica.
calif = float(input("Calificación: "))
#valoro la calificacion 
if calif < 70:
    print("insuficiente")
elif calif < 80:
    print("bien")
elif calif < 90:
    print("muy bien")
else:
    print("excelente")