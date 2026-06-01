# 🐾 Sistema de Gestión de Clínica Veterinaria

## 📖 Descripción
Este proyecto implementa un sistema orientado a objetos en **Python** para modelar el funcionamiento básico de una clínica veterinaria.  
Se aplican los principales conceptos de **POO**: herencia, asociación, agregación, composición y polimorfismo.

El sistema permite:
- Gestionar personas (Veterinarios, Recepcionistas, Clientes).
- Registrar mascotas asociadas a clientes.
- Crear consultas médicas con tratamientos.
- Generar facturas y procesar pagos con distintos métodos.

---

## 🏗️ Clases principales
- **Persona (abstracta)** → base para Veterinario, Recepcionista y Cliente.
- **Veterinario** → atiende mascotas.
- **Recepcionista** → registra clientes.
- **Cliente** → puede tener varias mascotas (agregación).
- **Mascota** → información básica de cada animal.
- **Consulta** → conecta mascota y veterinario (asociación) y crea tratamientos (composición).
- **Tratamiento** → parte de una consulta.
- **MetodoPago (abstracta)** → base para PagoEfectivo, PagoTarjeta y PagoTransferencia (polimorfismo).
- **Factura** → calcula costos y procesa pagos.

---

## ⚙️ Funcionalidades
1. Crear clientes y registrar mascotas.
2. Crear veterinarios y consultas.
3. Agregar tratamientos dentro de una consulta.
4. Generar facturas con subtotal, impuesto y total.
5. Pagar facturas con diferentes métodos de pago.

---

## 🚀 Ejecución de prueba
Ejemplo de flujo:

```python
# Crear cliente y mascotas
cliente = Cliente("Ana", "123", "3001234567")
mascota1 = Mascota("Firulais", "Perro", 5, 20)
mascota2 = Mascota("Misu", "Gato", 3, 5)
cliente.agregar_mascota(mascota1)
cliente.agregar_mascota(mascota2)

# Crear veterinario
vet = Veterinario("Carlos", "456", "Cirugía")

# Crear consulta con tratamientos
consulta = Consulta(mascota1, vet, "Dolor abdominal", "Gastritis")
consulta.crear_tratamiento("Medicamento A", 50000, 7)
consulta.crear_tratamiento("Dieta especial", 30000, 5)

# Generar factura y pagar
factura = Factura(consulta)
factura.calcular_total()
factura.pagar(PagoEfectivo())
factura.pagar(PagoTarjeta())