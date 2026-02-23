# Ejercicio 40. Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento.
precio = float(input("Precio original: "))
cupon = input("¿Tiene cupón? (si/no): ")
#asumo que el cupón es un porcentaje de descuento, osea que si se ingresa 20, se pondra un descuento del 20% al precio original.
if cupon == "si":
    valor_cupon = float(input("Valor del cupón: "))
    if valor_cupon > 0:
        # asumo que el valor del cupon es un porcentaje de descuento
        final = precio - (precio * valor_cupon / 100) 
    else:
        final = precio
else:
    final = precio
print("Precio final:", final)