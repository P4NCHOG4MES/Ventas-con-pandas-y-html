import pandas as pd
import matplotlib.pyplot as plt

datos = {
    'Producto': ['Televisor', 'Celular', 'Laptop', 'Tablet', 'Audífonos'],
    'Ventas': [150, 200, 250, 300, 100],
    'Precio': [750, 650, 900, 400, 120]
}

df = pd.DataFrame(datos)

html_tabla = df.to_html(index=False)

estadisticas = df.describe().to_html()

plt.bar(df['Producto'], df['Ventas'])
plt.title('Ventas por Producto')
plt.xlabel('Producto')
plt.ylabel('Ventas')
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("grafica_ventas.png")
plt.close()

html = f"""
<html>
<head><title>Reporte de Ventas</title></head>
<body>
<h1>Reporte de Ventas</h1>
<h2>Tabla de Datos</h2>
{html_tabla}

<h2>Estadísticas</h2>
{estadisticas}

<h2>Gráfica</h2>
<img src="grafica_ventas.png" alt="Gráfica de Ventas">
</body>
</html>
"""

with open("reporte_ventas.html", "w", encoding="utf-8") as f:
    f.write(html)
