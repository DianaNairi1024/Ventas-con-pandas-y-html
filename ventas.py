import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

datos = {
    "Producto": ['Televisor', 'Celular', 'Laptop', 'Tablet', 'Audífonos'],
    "Ventas": [150, 200, 250, 300, 100],
    "Precio": [750, 650, 900, 400, 120]
}

df = pd.DataFrame(datos)

html_tabla = df.to_html(index=False, classes="tabla-datos")
estadisticas = df.describe().to_html(classes="tabla-datos")

plt.bar(df['Producto'], df['Ventas'], color='skyblue', edgecolor='black')
plt.title('Ventas por Producto', fontsize=14)
plt.xlabel('Producto')
plt.ylabel('Ventas')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("grafica_ventas.png")
plt.close()

html = f"""
<html>
<head>
    <meta charset="UTF-8">
    <title>Reporte de Ventas</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f4f6f8;
            color: #333;
        }}
        h1 {{
            color: #2c3e50;
            text-align: center;
        }}
        h2 {{
            color: #34495e;
            border-bottom: 2px solid #3498db;
            padding-bottom: 5px;
        }}
        .tabla-datos {{
            border-collapse: collapse;
            width: 100%;
            margin-bottom: 30px;
        }}
        .tabla-datos th, .tabla-datos td {{
            border: 1px solid #ccc;
            padding: 10px;
            text-align: center;
        }}
        .tabla-datos th {{
            background-color: #3498db;
            color: white;
        }}
        .tabla-datos tr:nth-child(even) {{
            background-color: #ecf0f1;
        }}
        img {{
            display: block;
            margin: 0 auto;
            border: 2px solid #3498db;
            border-radius: 10px;
            box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        }}
    </style>
</head>
<body>
    <h1> Reporte de Ventas</h1>

    <h2>Tabla de Datos</h2>
    {html_tabla}

    <h2>Estadísticas Descriptivas</h2>
    {estadisticas}

    <h2>Gráfica de Ventas</h2>
    <img src="grafica_ventas.png" alt="Gráfica de Ventas" width="600">
</body>
</html>
"""

with open("reporte_ventas.html", "w", encoding="utf-8") as f:
    f.write(html)

print("✅ Reporte generado correctamente: 'reporte_ventas.html'")