import streamlit as st
import pandas as pd

st.set_page_config(page_title="Distribución Última Milla", page_icon="🛵")

st.title("🛵 Optimización de Última Milla")
st.markdown("Selección de proveedores y cálculo de costos por zona de entrega.")

# --- 1. BASE DE DATOS DE PROVEEDORES (Inventados) ---
# Estructura: Precio base por zona y tiempo estimado de entrega
data_proveedores = {
    "Proveedor": ["FedEx Regional", "Paquetexpress", "99 Minutos", "Local Puebla S.A."],
    "Zona Norte ($)": [250, 210, 180, 300],
    "Zona Sur ($)": [240, 200, 175, 120],  # Local es más barato en el sur (donde está su base)
    "Zona Este ($)": [260, 220, 190, 200],
    "Zona Oeste ($)": [255, 215, 185, 250],
    "Tiempo_Entrega": ["24-48h", "24-72h", "Mismo día", "2-4h"]
}

df_prov = pd.DataFrame(data_proveedores)

# --- 2. CONFIGURACIÓN DE LA ENTREGA ---
st.sidebar.header("Detalles del Envío")
zona_entrega = st.sidebar.selectbox("Selecciona la Zona de Destino:", ["Norte", "Sur", "Este", "Oeste"])
tipo_paquete = st.sidebar.radio("Tamaño del Paquete:", ["Pequeño (1-5kg)", "Mediano (6-15kg)", "Grande (+15kg)"])

# Ajuste de precio por tamaño (Multiplicador)
multiplicador = {"Pequeño (1-5kg)": 1.0, "Mediano (6-15kg)": 1.4, "Grande (+15kg)": 2.2}
factor_tamaño = multiplicador[tipo_paquete]

# --- 3. LÓGICA DE COMPARACIÓN ---
st.subheader(f"Comparativa de Proveedores para Zona {zona_entrega}")

# Extraer la columna de la zona seleccionada
columna_zona = f"Zona {zona_entrega} ($)"

# Calcular costo final por proveedor
df_analisis = df_prov[["Proveedor", columna_zona, "Tiempo_Entrega"]].copy()
df_analisis["Costo Final"] = df_analisis[columna_zona] * factor_tamaño

# --- 4. VISUALIZACIÓN ---
# Resaltar el más barato
mas_barato = df_analisis.loc[df_analisis["Costo Final"].idxmin()]

col1, col2 = st.columns([2, 1])

with col1:
    st.table(df_analisis[["Proveedor", "Costo Final", "Tiempo_Entrega"]])

with col2:
    st.success("### Recomendación")
    st.write(f"**Mejor Opción:** {mas_barato['Proveedor']}")
    st.write(f"**Costo:** ${mas_barato['Costo Final']:,.2f}")
    st.write(f"**Entrega:** {mas_barato['Tiempo_Entrega']}")

# --- 5. SIMULADOR DE RUTA (Costo total por múltiples paradas) ---
st.divider()
st.subheader("📦 Planificador de Ruta Multi-parada")
num_paradas = st.number_input("Número de entregas en esta zona:", min_value=1, value=5)

# Simulamos un descuento por volumen/paradas (Drop size)
costo_ruta_total = (mas_barato['Costo Final'] * num_paradas) * 0.85 # 15% descuento por ruta optimizada

st.info(f"El costo total optimizado por {num_paradas} paradas en la Zona {zona_entrega} con {mas_barato['Proveedor']} es de: **${costo_ruta_total:,.2f}**")
