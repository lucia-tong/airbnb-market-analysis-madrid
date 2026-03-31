# Análisis EDA de precios Airbnb Madrid para identificar el segmento de mercado óptimo

Un script en Python para explorar el mercado de alquiler turístico en Madrid y encontrar el rango de precio competitivo para un anfitrión nuevo, sin tener que filtrar a mano cada vez que cambien los datos.

---

## qué hace

carga los cinco archivos de datos de Airbnb Madrid (condiciones, host, ubicación, propiedad y reseñas), los une, limpia los nulos y aplica los filtros del segmento objetivo (precio entre 50€ y 200€, 1–2 habitaciones, mínimo de noches ≤ 7). sobre ese segmento calcula las métricas clave y genera cuatro gráficos listos para usar.

el análisis responde a preguntas concretas:
- ¿cuál es el precio mediano del mercado para propiedades similares?
- ¿qué barrios son más caros y cuáles más baratos dentro del segmento?
- ¿la política de cancelación afecta al precio?
- ¿qué amenities están asociados a precios más altos?

---

## estructura

```
├── run.py                          # script principal
├── pipeline.py                     # lógica del reporte y métricas
├── generate_data.py                # generación de datos de prueba
├── requirements.txt
├── README.md
├── airbnb_madrid_conditions.parquet
├── airbnb_madrid_host.parquet
├── airbnb_madrid_location.parquet
├── airbnb_madrid_property.parquet
└── airbnb_madrid_reviews.parquet
```

---

## cómo ejecutarlo

instalar dependencias:

```
pip install -r requirements.txt
```

con los datos reales (los cinco parquets en la raíz):

```
python run.py
```

si no tienes los datos, genera una muestra de prueba primero:

```
python generate_data.py
python run.py
```

los gráficos se guardan como png en la raíz: `plot_precio_distribucion.png`, `plot_precio_barrio.png`, `plot_politica_cancelacion.png`, `plot_amenities.png`.

---

## métricas que calcula

- total de propiedades en el dataset: 21.020
- propiedades en el segmento objetivo: 9.096
- precio mediano global: 65 €/noche
- precio mediano en segmento (50–200€): 79 €/noche
- precio medio en segmento: 88,72 €/noche
- % de superhosts en el segmento: 24,2%
- rating medio de reseñas: 92,5 / 100
- barrio más caro (mediana): Moncloa - Aravaca
- barrio más barato (mediana): Puente de Vallecas

---

## stack

`pandas` · `pyarrow` · `matplotlib` · `seaborn` · `numpy`

---

*entregable 2 — análisis de datos · dual máster en data & ai · nuclio digital school (euneiz)*
