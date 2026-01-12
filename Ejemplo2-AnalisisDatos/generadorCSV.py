import pandas as pd
import random
from datetime import datetime, timedelta

# Configuración
productos = ['Laptop', 'Mouse', 'Monitor', 'Teclado', 'Auriculares', 'Webcam']
precios_base = [800, 25, 200, 45, 60, 50]
datos = []

# Generar 100 filas de ventas aleatorias
fecha_inicio = datetime(2025, 1, 1)

for _ in range(100):
    idx = random.randint(0, len(productos) - 1)
    prod = productos[idx]
    precio = precios_base[idx] + random.uniform(-5, 10) # Variación de precio
    cant = random.randint(1, 5)
    # Fecha aleatoria en los primeros 4 meses del año
    fecha = fecha_inicio + timedelta(days=random.randint(0, 120))
    
    datos.append([fecha.strftime('%Y-%m-%d'), prod, cant, round(precio, 2)])

# Crear DataFrame y guardar
df_inicial = pd.DataFrame(datos, columns=['fecha', 'producto', 'cantidad', 'precio'])
df_inicial.to_csv('ventas.csv', index=False)

print("✅ Archivo 'ventas.csv' generado con éxito.")