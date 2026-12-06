# ========================================================
# ESCENARIO 4: Control de Flujo en Destiladora de Bioetanol
# Sensor: Flujómetro Electromagnético
# Variable: Caudal (L/min)
# JUAN ALEJANDRO LEIVA ROSERO
# ========================================================

caudal = 10.0          # Caudal inicial (L/min)
lote_descartado = False  # Bandera de trazabilidad

for ciclo in range(50):
    print(f"[Ciclo {ciclo+1}] Caudal actual: {caudal:.2f} L/min")

    # --- Jerarquía semántica: seguridad PRIMERO ---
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

# --- Trazabilidad final del lote ---
if lote_descartado:
    print("\n>>> Lote DESCARTADO por turbulencia destructiva.")
else:
    print("\n>>> Lote FINALIZADO correctamente (50 ciclos completados).")