import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Configuración general de la página
st.set_page_config(
    page_title="Dashboard BVC Colombia (2015–2025)",
    page_icon="🇨🇴",
    layout="wide",
)

# Título y subtítulo llamativos con emojis
st.title("🇨🇴📈 Pulso Bursátil de Colombia: Bolsa de Valores (2015–2025)")
st.markdown(
    "### 📊 *Explora precios, liquidez, dividendos y volatilidad de los principales emisores colombianos*"
)
st.divider()


# 2. Función para cargar los datos desde data/datos.csv
@st.cache_data
def cargar_datos(ruta: str) -> pd.DataFrame:
    df = pd.read_csv(ruta)
    df["fecha"] = pd.to_datetime(df["fecha"])
    # Aseguramos que las columnas booleanas sean de tipo bool
    for col in ["en_canasta_colcap", "alta_volatilidad", "mes_pago_dividendo"]:
        if col in df.columns:
            df[col] = df[col].astype(bool)
    return df


try:
    df = cargar_datos("data/datos.csv")
except FileNotFoundError:
    st.error(
        "⚠️ No se encontró el archivo en `data/datos.csv`. "
        "Asegúrate de crear la carpeta `data` y guardar allí tu archivo CSV."
    )
    st.stop()

# 3. Filtros interactivos (Dropdowns y Checkboxes)
st.sidebar.header("🎛️ Filtros del Mercado")

sectores = ["Todos"] + sorted(df["sector"].dropna().unique().tolist())
sector_sel = st.sidebar.selectbox("🏭 Selecciona un sector (Dropdown)", sectores)

emisores_base = df if sector_sel == "Todos" else df[df["sector"] == sector_sel]
emisores = ["Todos"] + sorted(emisores_base["emisor"].dropna().unique().tolist())
emisor_sel = st.sidebar.selectbox("🏢 Selecciona un emisor (Dropdown)", emisores)

tendencias = ["Todas"] + sorted(df["tendencia_dia"].dropna().unique().tolist())
tendencia_sel = st.sidebar.selectbox("📉 Tendencia de la jornada (Dropdown)", tendencias)

st.sidebar.markdown("---")
st.sidebar.subheader("☑️ Filtros rápidos (Checkboxes)")
solo_colcap = st.sidebar.checkbox("Solo acciones en canasta COLCAP", value=False)
solo_alta_vol = st.sidebar.checkbox("Solo jornadas de alta volatilidad", value=False)
solo_dividendo = st.sidebar.checkbox("Solo meses de pago de dividendo", value=False)

# Aplicar filtros al DataFrame
df_filtrado = df.copy()

if sector_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["sector"] == sector_sel]

if emisor_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["emisor"] == emisor_sel]

if tendencia_sel != "Todas":
    df_filtrado = df_filtrado[df_filtrado["tendencia_dia"] == tendencia_sel]

if solo_colcap:
    df_filtrado = df_filtrado[df_filtrado["en_canasta_colcap"]]

if solo_alta_vol:
    df_filtrado = df_filtrado[df_filtrado["alta_volatilidad"]]

if solo_dividendo:
    df_filtrado = df_filtrado[df_filtrado["mes_pago_dividendo"]]

# Métricas rápidas de resumen
m1, m2, m3, m4 = st.columns(4)
m1.metric("📌 Registros filtrados", len(df_filtrado))
m2.metric(
    "💰 Monto negociado total (COP)",
    f"${df_filtrado['monto_negociado_cop'].sum():,.0f}" if not df_filtrado.empty else "$0",
)
m3.metric(
    "📊 Variación diaria prom. (%)",
    f"{df_filtrado['variacion_diaria_pct'].mean():.2f}%" if not df_filtrado.empty else "0.00%",
)
m4.metric(
    "⚡ Volatilidad intradía prom. (%)",
    f"{df_filtrado['volatilidad_intradia_pct'].mean():.2f}%" if not df_filtrado.empty else "0.00%",
)

st.markdown("")

# 4. Checkbox para mostrar/ocultar vista previa interactiva del DataFrame filtrado
mostrar_tabla = st.checkbox(
    "👀 Mostrar vista previa del DataFrame filtrado (primeras 8 filas)",
    value=True,
)

if mostrar_tabla:
    if df_filtrado.empty:
        st.warning("No hay filas que cumplan con los filtros seleccionados.")
    else:
        st.dataframe(
            df_filtrado.head(8),
            use_container_width=True,
            hide_index=True,
        )

st.divider()

if df_filtrado.empty:
    st.info("Ajusta los filtros de la barra lateral para visualizar los gráficos.")
    st.stop()

# 5 y 6. Tres gráficos interactivos con Plotly Express (diseño limpio y ancho completo)
# Fila superior: Gráfico 1 (Barras) y Gráfico 2 (Donut / Pie)
col_izq, col_der = st.columns(2)

with col_izq:
    barras_df = (
        df_filtrado.groupby("emisor", as_index=False)["monto_negociado_cop"]
        .sum()
        .sort_values("monto_negociado_cop", ascending=True)
    )
    fig_barras = px.bar(
        barras_df,
        x="monto_negociado_cop",
        y="emisor",
        orientation="h",
        title="💵 Monto Negociado Total por Emisor (COP)",
        labels={
            "monto_negociado_cop": "Monto Negociado (COP)",
            "emisor": "Emisor",
        },
        color="monto_negociado_cop",
        color_continuous_scale="Tealgrn",
        template="plotly_white",
    )
    fig_barras.update_layout(
        coloraxis_showscale=False,
        margin=dict(l=10, r=10, t=45, b=10),
        hovermode="y unified",
    )
    st.plotly_chart(fig_barras, use_container_width=True)

with col_der:
    fig_donut = px.pie(
        df_filtrado,
        names="nivel_liquidez",
        values="monto_negociado_cop",
        hole=0.45,
        title="💧 Participación del Monto por Nivel de Liquidez",
        color="nivel_liquidez",
        color_discrete_map={
            "Alta": "#1B9E77",
            "Media": "#386CB0",
            "Baja": "#E7298A",
        },
        template="plotly_white",
    )
    fig_donut.update_traces(textposition="inside", textinfo="percent+label")
    fig_donut.update_layout(
        margin=dict(l=10, r=10, t=45, b=10),
        legend_title_text="Liquidez",
    )
    st.plotly_chart(fig_donut, use_container_width=True)

# Fila inferior: Gráfico 3 (Histograma a ancho completo)
fig_hist = px.histogram(
    df_filtrado,
    x="variacion_diaria_pct",
    nbins=25,
    color="tendencia_dia",
    marginal="box",
    title="📉 Distribución de la Variación Diaria (%)",
    labels={
        "variacion_diaria_pct": "Variación Diaria (%)",
        "tendencia_dia": "Tendencia del Día",
    },
    color_discrete_map={
        "Alcista": "#2E8B57",
        "Bajista": "#D9534F",
        "Neutral": "#7F8C8D",
    },
    template="plotly_white",
)
fig_hist.update_layout(
    bargap=0.08,
    margin=dict(l=10, r=10, t=45, b=10),
)
st.plotly_chart(fig_hist, use_container_width=True)