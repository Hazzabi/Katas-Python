# Ejercicio 35. Crea la clase UsuarioBanco
class UsuarioBanco:
    
    def __init__(self, nombre, saldo, cuenta_corriente=True):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= cantidad
        otro_usuario.saldo += cantidad

    def agregar_dinero(self, cantidad):
        self.saldo += cantidad
# Realizo pruebas con la clase UsuarioBanco
andres = UsuarioBanco("Andres", 1000)
maria = UsuarioBanco("Maria", 500)
andres.retirar_dinero(200)
print("Saldo de Andres:", andres.saldo)  
andres.transferir_dinero(maria, 300)
print("Saldo de Andres despues de transf:", andres.saldo) 
print("Saldo de Maria:", maria.saldo) 
