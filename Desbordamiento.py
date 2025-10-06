class Pila:
    def __init__(self, capacidad):
        self.items = []
        self.capacidad = capacidad

    def insertar(self, elemento):
        if len(self.items) >= self.capacidad:
            print("Error: Desbordamiento (la pila está llena)")
        else:
            self.items.append(elemento)
            print(f"Insertar {elemento} -> {self.items}")

    def eliminar(self):
        if len(self.items) == 0:
            print("Error: Subdesbordamiento (la pila está vacía)")
        else:
            eliminado = self.items.pop()
            print(f"Eliminar {eliminado} -> {self.items}")


pila = Pila(8)

pila.insertar("X")
pila.insertar("Y")
pila.eliminar()   
pila.eliminar()   
pila.eliminar()  
pila.insertar("V")
pila.insertar("W")
pila.eliminar()   
pila.insertar("R")

print("\nPila final:", pila.items)
print("Número de elementos:", len(pila.items))
