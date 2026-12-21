class MaquinaPolaca:
    def __init__(self, marca, leche, polaca, vasos):
        self.marca = marca
        self.leche = leche
        self.polaca = polaca
        self.vasos = vasos
        self.encendida = False

    def encender(self):
        self.encendida = True
        print(f"La maquina {self.marca} esta encendida.")

    def preparar_polaca(self):
        if not self.encendida:
            print("Primero debe encender la maquina.")
        elif self.leche >= 200 and self.polaca >= 50 and self.vasos >= 1:
            self.leche -= 200
            self.polaca -= 50
            self.vasos -= 1
            print("¡Polaca ecuatoriana preparada correctamente!")
        else:
            print("No hay suficientes ingredientes o vasos.")

    def recargar(self, leche, polaca, vasos):
        self.leche += leche
        self.polaca += polaca
        self.vasos += vasos
        print("La maquina ha sido recargada correctamente.")

    def mostrar_informacion(self):
        print("\n--- INFORMACION DE LA MAQUINA ---")
        print(f"Marca: {self.marca}")
        print(f"Leche disponible: {self.leche} ml")
        print(f"Polaca disponible: {self.polaca} gramos")
        print(f"Vasos disponibles: {self.vasos}")
        print(f"Estado: {'Encendida' if self.encendida else 'Apagada'}")



maquina1 = MaquinaPolaca("Polaca Express", 1000, 250, 5)
maquina2 = MaquinaPolaca("Sabor Ecuatoriano", 600, 150, 3)

print("=== PRIMERA MAQUINA ===")
maquina1.encender()
maquina1.preparar_polaca()
maquina1.preparar_polaca()
maquina1.mostrar_informacion()

print("\n=== SEGUNDA MAQUINA ===")
maquina2.encender()
maquina2.preparar_polaca()
maquina2.recargar(400, 100, 2)
maquina2.preparar_polaca()
maquina2.mostrar_informacion()
