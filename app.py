import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Ventas por Producto", page_icon="📊", layout="wide")

@st.cache_data(ttl=300)
def cargar_datos():
    return pd.read_csv("data/ventas.csv")

df = cargar_datos()

st.title("📊 Ventas por Producto")
st.caption("Datos extraídos desde SQL Server · Se actualiza con cada push a GitHub")

col_f1, col_f2 = st.columns([2, 1])
with col_f1:
    categorias = ["Todas"] + sorted(df["categoria"].unique().tolist())
    seleccion = st.selectbox("Categoría", categorias)
with col_f2:
    orden = st.selectbox("Ordenar por", ["vtas_productos", "cantidad", "marketing"])

df_filtrado = df if seleccion == "Todas" else df[df["categoria"] == seleccion]
df_filtrado = df_filtrado.sort_values(orden, ascending=False)

k1, k2, k3, k4 = st.columns(4)
k1.metric("💰 Ventas totales",  f"${df_filtrado['vtas_productos'].sum():,.0f}")
k2.metric("📦 Unidades",        f"{df_filtrado['cantidad'].sum():,}")
k3.metric("📣 Marketing",       f"${df_filtrado['marketing'].sum():,.0f}")
k4.metric("🛒 Productos",       len(df_filtrado))

st.divider()

st.subheader("Detalle por producto")
st.dataframe(
    df_filtrado.reset_index(drop=True),
    use_container_width=True,
    column_config={
        "vtas_productos": st.column_config.NumberColumn("Ventas $", format="$%,.0f"),
        "marketing":      st.column_config.NumberColumn("Marketing $", format="$%,.0f"),
        "cantidad":       st.column_config.NumberColumn("Cantidad"),
    }
)

g1, g2 = st.columns(2)
with g1:
    st.subheader("Ventas por producto")
    fig1 = px.bar(
        df_filtrado.sort_values("vtas_productos", ascending=True),
        x="vtas_productos",
        y="producto",
        orientation="h",
        color="categoria",
        color_discrete_sequence=px.colors.qualitative.Set2,
        height=600
    )
    fig1.update_layout(
        yaxis={"categoryorder": "total ascending"},
        showlegend=False,
        margin=dict(l=150)
    )
    st.plotly_chart(fig1, use_container_width=True)

with g2:
    st.subheader("Ventas vs Marketing")
    fig2 = px.scatter(
        df_filtrado,
        x="marketing",
        y="vtas_productos",
        color="categoria",
        size="cantidad",
        hover_name="producto",
        color_discrete_sequence=px.colors.qualitative.Set2,
        height=600
    )
    fig2.update_traces(textposition="top center")
    st.plotly_chart(fig2, use_container_width=True)