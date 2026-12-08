import pandas as pd

print("--- DEEPMAT-DISCOVERY: MÓDULO 1 INICIADO ---")

# 1. CARGAR Y LIMPIAR
try:
    # Leemos el archivo real
    df_raw = pd.read_csv("datosia.txt")
    print("[OK] Archivo cargado con éxito.")
    
    # Limpiamos adentro del try (solo si se cargó bien)
    df_limpio = df_raw.dropna()
    print(f"[INFO] Datos originales: {len(df_raw)} filas. Datos limpios: {len(df_limpio)} filas.")
    
    # 2. SEPARAR
    X = df_limpio[["Presión_GPa"]]
    y = df_limpio["Temperatura_Critica_K"]

    print("\n--- Vista previa de las pistas (X) ---")
    print(X)
    print("\n--- Vista previa de los objetivos (y) ---")
    print(y)

except FileNotFoundError:
    print("[ERROR] No se encontró el archivo 'datosia.csv'. Verificá que esté en la misma carpeta que min.py.")
