import random
import time

print("--- DEEPMAT-DISCOVERY: MÓDULO 3 (MOTOR DE INVENCIÓN) ---")

# Nuestras materias primas para inventar
elementos = ["Carbono", "Boro", "Nitrogeno", "Azufre"]

print("Mezclando átomos a alta velocidad... Buscando candidatos:\n")

# Hacemos un bucle para que invente 5 materiales aleatorios
for i in range(1, 6):
    # Elegimos dos elementos al azar
    elem1 = random.choice(elementos)
    elem2 = random.choice(elementos)
    
    # Si salen iguales, los cambiamos para que sea una mezcla
    if elem1 == elem2:
        elem2 = "Hidrogeno"
        
    # Inventamos una presión al azar entre 0 y 50 GPa
    presion_inventada = round(random.uniform(0.0, 50.0), 1)
    
    print(f"Material {i} Inventado -> Mezcla: {elem1} + {elem2} | Presión: {presion_inventada} GPa")
    time.sleep(0.5) # Pausa de medio segundo para ver el efecto

print("\n[OK] ¡5 estructuras teóricas generadas con éxito!")
