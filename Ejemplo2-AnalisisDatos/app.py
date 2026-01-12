import pandas as pd
import matplotlib.pyplot as plt

# 1. Cargar datos del CSV
# Usamos parse_dates para que Python reconozca las fechas automáticamente
df = pd.read_csv('ventas.csv', parse_dates=['fecha'])

# Crear columna de ingresos y mes
df['ingreso'] = df['cantidad'] * df['precio']
df['mes'] = df['fecha'].dt.to_period('M')

# 2. Calcular ventas totales por mes
ventas_por_mes = df.groupby('mes')['ingreso'].sum()
ventas_por_mes.index = ventas_por_mes.index.astype(str) # Convertir a texto para graficar

# 3. Determinar producto más vendido y con mayor ingresos
ventas_prod = df.groupby('producto').agg({
    'cantidad': 'sum',
    'ingreso': 'sum'
})

mas_vendido = ventas_prod['cantidad'].idxmax()
mayor_ingreso = ventas_prod['ingreso'].idxmax() # Aquí se define

print("--- RESULTADOS DEL ANÁLISIS ---")
print(f"Ventas totales por mes:\n{ventas_por_mes}\n")
print(f"Producto más vendido (unidades): {mas_vendido} ({ventas_prod.loc[mas_vendido, 'cantidad']} uds)")
print(f"Producto con mayores ingresos: {mayor_ingreso} ({ventas_prod.loc[mayor_ingreso, 'ingreso']:.2f} €)")

# 4. Graficar ventas por mes
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1) # Crear espacio para dos gráficos (1 fila, 2 columnas, posición 1)
ventas_por_mes.plot(kind='bar', color='skyblue')
plt.title("Ventas por Mes")
plt.ylabel("Ingresos (€)")
plt.xticks(rotation=45)

# 5. Graficar top 5 productos por ingresos
plt.subplot(1, 2, 2) # Posición 2
top5 = ventas_prod.nlargest(5, 'ingreso')
plt.bar(top5.index, top5['ingreso'], color='salmon')
plt.title("Top 5 Productos (Ingresos)")
plt.xticks(rotation=45)



plt.tight_layout()
plt.savefig("reporte_ventas.png") # Guarda la imagen
plt.show() # Muestra la ventana con los gráficos