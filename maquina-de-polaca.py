class MaquinaDePolaca:
    def __init__(self, marca, agua, cafe):
        self.marca = marca
        self.agua = agua
        self.cafe = cafe
        self.encendida = False

    def encender(self):
        self.encendida = True
        print(f"La maquina de polaca {self.marca} esta encendida.")

    def preparar_polaca(self):
        if not self.encendida:
            print("Primero debe encender la maquina.")
        elif self.agua >= 100 and self.cafe >= 20:
            self.agua -= 100
            self.cafe -= 20
            print(f"Polaca preparada en la maquina {self.marca}.")
        else:
            print("No hay suficientes recursos para preparar la polaca.")

    def recargar(self, agua, cafe):
        self.agua += agua
        self.cafe += cafe
        print("Recursos recargados correctamente.")

    def mostrar_informacion(self):
        print("\n--- INFORMACION DE LA MAQUINA ---")
        print(f"Marca: {self.marca}")
        print(f"Agua disponible: {self.agua} ml")
        print(f"Cafe disponible: {self.cafe} gramos")
        print(f"Estado: {'Encendida' if self.encendida else 'Apagada'}")


maquina1 = MaquinaDePolaca("PolacaMax", 500, 100)
maquina2 = MaquinaDePolaca("PolacaPro", 300, 60)

maquina1.encender()
maquina1.preparar_polaca()
maquina1.mostrar_informacion()

maquina2.encender()
maquina2.preparar_polaca()
maquina2.recargar(200, 40)
maquina2.preparar_polaca()
maquina2.mostrar_informacion()
