# Diccionario anidado corregido del Escenario 3
modbus_tuf = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
    "0x03": {"unit": "m/s", "multiplier": 0.01, "modbus_type": "Input"},
    "0x09": {"unit": "m3", "multiplier": 1.0, "modbus_type": "Holding"}
}

def consultar_registro(diccionario):
    intentos = 0
    max_intentos = 3  # Control numérico para evitar desbordamiento de memoria

    print("=== SISTEMA DE CONSULTA TUF-2000M ===")

    while intentos < max_intentos:
        direccion = input("\nIngrese la dirección hexadecimal (ej. 0x01) o 'salir': ").strip().lower()

        if direccion == 'salir':
            print("Cerrando el sistema de consulta...")
            break

        # Uso del método seguro .get()
        registro = diccionario.get(direccion)

        if registro:
            print(f"\n[ÉXITO] Datos del Registro {direccion}:")
            for clave, valor in registro.items():
                print(f" - {clave}: {valor}")
        else:
            print(f"\n[ERROR] La dirección '{direccion}' no existe en el mapa de memoria.")
            intentos += 1
            print(f"Intentos fallidos: {intentos} de {max_intentos}.")

            if intentos == max_intentos:
                print("Límite de intentos alcanzado. Bloqueando consultas por seguridad.")

# Ejecución del programa
consultar_registro(modbus_tuf)