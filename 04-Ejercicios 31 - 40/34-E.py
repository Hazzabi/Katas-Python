# Ejercicio 34. Crea la clase Arbol
class Arbol:
    #El tronco del arbol se representa con un numero entero que indica su altura.
    def __init__(self):
        self.tronco = 1  
        self.ramas = []  
        #cada rama se representa con un numero entero que indica su longitud.
    def crecer_tronco(self):
        self.tronco += 1
        #cada vez que el tronco crece, se añade una nueva rama de longitud 1.
    def nueva_rama(self):
        self.ramas.append(1)  
        #cada vez que las ramas crecen, su longitud aumenta en 1.
    def crecer_ramas(self):
        for i in range(len(self.ramas)):
            self.ramas[i] += 1
            #si el tronco alcanza una altura de 5 o mas, se añade una nueva rama de longitud 1.
    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            del self.ramas[posicion]
            #si el tronco alcanza una altura de 5 o mas, se añade una nueva rama de longitud 1.
    def info_arbol(self):
        return (self.tronco, len(self.ramas), self.ramas)
    
# asi que sus casos de uso serian:
arbol = Arbol()
arbol.crecer_tronco()
arbol.nueva_rama()
arbol.quitar_rama(0)
print(arbol.info_arbol())