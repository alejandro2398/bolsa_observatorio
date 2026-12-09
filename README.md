# 🇨🇴📈 Pulso Bursátil de Colombia: Dashboard Interactivo de la BVC (2015–2025)

> **Transforma datos bursátiles en decisiones visuales:** una aplicación web interactiva construida con **Python**, **Streamlit** y **Plotly Express** para explorar precios, liquidez, dividendos y volatilidad de los principales emisores de la **Bolsa de Valores de Colombia (BVC)** entre 2015 y 2025.

¡Bienvenido a este proyecto de portafolio de datos! Aquí combino visualización interactiva, exploración dinámica y diseño limpio para analizar el comportamiento histórico del mercado accionario colombiano a través de **150 registros** distribuidos entre emisores representativos (como *ECOPETROL*, *BCOLOMBIA*, *PFBCOLOM*, *ISA*, *GEB*, *GRUPOSURA*, *NUTRESA*, entre otros), sectores económicos y ciclos del mercado.

---

## ✨ ¿Qué ofrece esta aplicación?

* **🎛️ Filtros interactivos en tiempo real:** filtra por **sector**, **emisor** (dependiente del sector elegido) y **tendencia de la jornada** mediante menús desplegables, además de **checkboxes** para aislar acciones en la canasta **COLCAP**, jornadas de **alta volatilidad** o **meses de pago de dividendo**.
* **📌 KPIs dinámicos:** indicadores clave que se recalculan automáticamente al cambiar los filtros (total de registros, monto negociado total en COP, variación diaria promedio y volatilidad intradía promedio).
* **👀 Vista previa configurable:** muestra u oculta una tabla interactiva con las primeras **8 filas** del conjunto de datos filtrado.
* **📊 Tres gráficos interactivos con Plotly Express:**
  1. **Gráfico de barras horizontales:** monto negociado total (`COP`) por emisor.
  2. **Gráfico de dona (*donut chart*):** participación del monto negociado según el nivel de liquidez (*Alta*, *Media*, *Baja*).
  3. **Histograma con boxplot marginal:** distribución de la variación diaria (`%`) segmentada por tendencia del día (*Alcista*, *Bajista*, *Neutral*).

---

## 🗂️ Estructura del repositorio

```text
pulso-bvc-colombia/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── datos.csv# bolsa_observatorio