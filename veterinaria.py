from abc import ABC, abstractmethod

class Persona(ABC):
    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento

    @abstractmethod
    def mostrar_rol(self):
        pass

class Veterinario(Persona):
    def __init__(self, nombre, documento, especialidad):
        super().__init__(nombre, documento)
        self.especialidad = especialidad

    def mostrar_rol(self):
        return f"Veterinario: {self.nombre}, Especialidad: {self.especialidad}"

    def atender_mascota(self, mascota):
        return f"{self.nombre} está atendiendo a {mascota.nombre}"
    
class Recepcionista(Persona):
    def mostrar_rol(self):
        return f"Recepcionista: {self.nombre}"

    def registrar_cliente(self, cliente):
        return f"{self.nombre} ha registrado al cliente {cliente.nombre}"
    
class Cliente(Persona):
    def __init__(self, nombre, documento, telefono):
        super().__init__(nombre, documento)
        self.telefono = telefono
        self.mascotas = []

    def mostrar_rol(self):
        return f"Cliente: {self.nombre}, Teléfono: {self.telefono}"

    def agregar_mascota(self, mascota):
        self.mascotas.append(mascota)
        return f"{mascota.nombre} ha sido agregada a la lista de mascotas de {self.nombre}"
    
    def mostrar_mascotas(self):
        if not self.mascotas:
            return f"{self.nombre} no tiene mascotas registradas."
        return f"Las mascotas de {self.nombre} son: " + ", ".join(mascota.nombre for mascota in self.mascotas)
    
class Mascota:
    def __init__(self, nombre, especie, edad, peso):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.peso = peso

    def mostrar_info(self):
        return f"Mascota: {self.nombre}, Especie: {self.especie}, Edad: {self.edad} años, Peso: {self.peso} kg"
    
class Tratamiento:
    def __init__(self, nombre, costo, duracion_dias):
        self.nombre = nombre
        self.costo = costo
        self.duracion_dias = duracion_dias

    def mostrar_tratamiento(self):
        return f"Tratamiento: {self.nombre}, Costo: ${self.costo}, Duración: {self.duracion_dias} días"

class Consulta:
    def __init__(self, mascota, veterinario, motivo):
        self.mascota = mascota
        self.veterinario = veterinario
        self.motivo = motivo
        self.diagnostico = None
        self.tratamientos = []

    def crear_tratamiento(self, nombre, costo, duracion_dias):
        tratamiento = Tratamiento(nombre, costo, duracion_dias)
        self.tratamientos.append(tratamiento)
        return tratamiento

    def mostrar_resumen(self):
        resumen = f"Consulta para {self.mascota.nombre} atendida por {self.veterinario.nombre}\nMotivo: {self.motivo}\n"
        if self.diagnostico:
            resumen += f"Diagnóstico: {self.diagnostico}\n"
        if self.tratamientos:
            resumen += "Tratamientos:\n"
            for tratamiento in self.tratamientos:
                resumen += f"- {tratamiento.mostrar_tratamiento()}\n"
        return resumen

    def calcular_costo_consulta(self):
        return sum(tratamiento.costo for tratamiento in self.tratamientos)

class MetodoPago(ABC):
    @abstractmethod
    def procesar_pago(self, monto):
        pass

class PagoEfectivo(MetodoPago):
    def procesar_pago(self, monto):
        return f"Pago en efectivo procesado por un monto de ${monto}"
    
class PagoTarjeta(MetodoPago):
    def procesar_pago(self, monto):
        return f"Pago con tarjeta procesado por un monto de ${monto}"
    
class PagoTransferencia(MetodoPago):
    def procesar_pago(self, monto):
        return f"Pago por transferencia procesado por un monto de ${monto}"

class Factura:
    def __init__(self, consulta):
        self.consulta = consulta
        self.subtotal = consulta.calcular_costo_consulta()
        self.impuesto = self.subtotal * 0.21
        self.total = self.subtotal + self.impuesto

    def calcular_total(self):
        return self.total

    def pagar(self, metodo_pago):
        return metodo_pago.procesar_pago(self.total)

cliente1 = Cliente("Juan Pérez", "12345678", "555-1234")
mascota1 = Mascota("Firulais", "Perro", 5, 20)
mascota2 = Mascota("Michi", "Gato", 3, 5)
cliente1.agregar_mascota(mascota1)
cliente1.agregar_mascota(mascota2)

veterinario1 = Veterinario("Dra. Gómez", "87654321", "Medicina Interna")
consulta1 = Consulta(mascota1, veterinario1, "Revisión general")
consulta1.crear_tratamiento("Vacunación", 50, 1)
consulta1.crear_tratamiento("Desparasitación", 30, 1)
consulta1.diagnostico = "Mascota sana, se recomienda vacunación anual."

factura1 = Factura(consulta1)
print(consulta1.mostrar_resumen())
print(f"Subtotal: ${factura1.subtotal:.2f}")
print(f"Impuesto: ${factura1.impuesto:.2f}")
print(f"Total a pagar: ${factura1.total:.2f}")
metodo_pago = PagoTarjeta()
print(factura1.pagar(metodo_pago))

veterinario2 = Veterinario("Dr. Martínez", "11223344", "Cirugía")
consulta2 = Consulta(mascota2, veterinario2, "Dolor abdominal")
consulta2.crear_tratamiento("Ultrasonido abdominal", 100, 1)
consulta2.crear_tratamiento("Cirugía exploratoria", 500, 3)
consulta2.diagnostico = "Se detectó una obstrucción intestinal, se recomienda cirugía."
factura2 = Factura(consulta2)
print(consulta2.mostrar_resumen())
print(f"Subtotal: ${factura2.subtotal:.2f}")
print(f"Impuesto: ${factura2.impuesto:.2f}")
print(f"Total a pagar: ${factura2.total:.2f}")
metodo_pago2 = PagoEfectivo()