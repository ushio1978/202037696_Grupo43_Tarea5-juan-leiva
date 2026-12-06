"""Sistema integrado de control de flujo y consulta Modbus.

Módulo unificado para destiladora de bioetanol (Escenario 4) y
caudalímetro ultrasónico TUF-2000M bajo estándar PEP 8.
Autor: Juan Alejandro Leiva Rosero
"""

MODBUS_TUF = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
    "0x03": {"unit": "m/s", "multiplier": 0.01, "modbus_type": "Input"},
    "0x09": {"unit": "m3", "multiplier": 1.0, "modbus_type": "Holding"},
}


def ejecutar_control_flujo():
    """Simula 50 ciclos de control de caudal y trazabilidad de lote."""
    caudal = 10.0  # Caudal inicial (L/min)
    lote_descartado = False  # Bandera de trazabilidad

    for ciclo in range(50):
        print(f"[Ciclo {ciclo + 1}] Caudal actual: {caudal:.2f} L/min")

        # Jerarquía semántica: seguridad primero
        if caudal > 25:
            print("VALIDACIÓN: Lote descartado por turbulencia")
            lote_descartado = True
            break
        elif caudal < 12:
            print("Ajuste: Abriendo electroválvula de entrada")
            caudal += 1.5
        elif 12 <= caudal <= 18:
            print("Ajuste: Caudal de destilación en zona óptima")
            caudal += 0.1
        else:  # caudal > 18 y <= 25
            print("Ajuste: Cerrando compuerta por exceso de flujo")
            caudal -= 2.0

    # Trazabilidad final del lote
    if lote_descartado:
        print("\n>>> Lote DESCARTADO por turbulencia destructiva.")
    else:
        print("\n>>> Lote FINALIZADO correctamente (50 ciclos completados).")


def consultar_registro(diccionario):
    """Consulta de forma segura una dirección en el mapa Modbus."""
    intentos = 0
    max_intentos = 3  # Control numérico para evitar desbordamiento

    print("\n=== SISTEMA DE CONSULTA TUF-2000M ===")

    while intentos < max_intentos:
        mensaje = "\nIngrese la dirección hexadecimal (ej. 0x01) o 'salir': "
        direccion = input(mensaje).strip().lower()

        if direccion == "salir":
            print("Cerrando el sistema de consulta...")
            break

        # Uso del método seguro .get()
        registro = diccionario.get(direccion)

        if registro:
            print(f"\n[ÉXITO] Datos del Registro {direccion}:")
            for clave, valor in registro.items():
                print(f" - {clave}: {valor}")
        else:
            print(
                f"\n[ERROR] La dirección '{direccion}' "
                "no existe en el mapa de memoria."
            )
            intentos += 1
            print(f"Intentos fallidos: {intentos} de {max_intentos}.")

            if intentos == max_intentos:
                print(
                    "Límite de intentos alcanzado. "
                    "Bloqueando consultas por seguridad."
                )


if __name__ == "__main__":
    ejecutar_control_flujo()
    consultar_registro(MODBUS_TUF)