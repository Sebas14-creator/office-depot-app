import streamlit as st

# 1. Configuración de diseño avanzado (modo ancho y título)
st.set_page_config(page_title="Office Depot Pro", layout="wide", page_icon="🏢")

# 2. Lógica de "Memoria" (Session State) para que la app sea interactiva
if 'papel' not in st.session_state:
    st.session_state.papel = 50
if 'impresoras' not in st.session_state:
    st.session_state.impresoras = 15
if 'boligrafos' not in st.session_state:
    st.session_state.boligrafos = 100

# 3. Menú Lateral (Sidebar) interactivo
with st.sidebar:
    st.title("🎛️ Controles POS")
    st.write("Presiona el botón para simular clientes comprando en la tienda.")
    
    # Botón que resta inventario
    if st.button("🛒 Simular Venta Rápida", use_container_width=True):
        st.session_state.papel -= 7
        st.session_state.impresoras -= 2
        st.session_state.boligrafos -= 18
    
    st.divider()
    st.write("💡 **Nota JIT:** Si el inventario llega a rojo, aparecerá el botón automático de reabastecimiento.")

# 4. Diseño del Panel Principal
st.title("🏢 Dashboard Logístico SCM - Office Depot")
st.markdown("Monitor de Inventario en Tiempo Real con Integración **Justo a Tiempo (JIT)**")
st.divider()

# Creamos 3 columnas para los productos
col1, col2, col3 = st.columns(3)

# --- COLUMNA 1: PAPEL ---
with col1:
    st.subheader("📄 Cajas de Papel")
    st.metric("Existencias Actuales", f"{st.session_state.papel} cajas")
    
    # Barra de progreso matemática (evita que baje de 0 para que no marque error)
    progreso_papel = max(0.0, min(st.session_state.papel / 50.0, 1.0))
    st.progress(progreso_papel)
    
    # Lógica JIT: Si baja de 15, lanza alerta y muestra el botón de compra
    if st.session_state.papel <= 15:
        st.error("⚠️ Alerta JIT: Nivel Crítico")
        if st.button("🚚 Reabastecer Papel"):
            st.session_state.papel = 50
            st.rerun() # Actualiza la pantalla al instante

# --- COLUMNA 2: IMPRESORAS ---
with col2:
    st.subheader("🖨️ Impresoras")
    st.metric("Existencias Actuales", f"{st.session_state.impresoras} equipos")
    
    progreso_impresoras = max(0.0, min(st.session_state.impresoras / 15.0, 1.0))
    st.progress(progreso_impresoras)
    
    if st.session_state.impresoras <= 4:
        st.error("⚠️ Alerta JIT: Nivel Crítico")
        if st.button("🚚 Reabastecer Impresoras"):
            st.session_state.impresoras = 15
            st.rerun()

# --- COLUMNA 3: BOLÍGRAFOS ---
with col3:
    st.subheader("🖊️ Bolígrafos")
    st.metric("Existencias Actuales", f"{st.session_state.boligrafos} paquetes")
    
    progreso_boligrafos = max(0.0, min(st.session_state.boligrafos / 100.0, 1.0))
    st.progress(progreso_boligrafos)
    
    if st.session_state.boligrafos <= 20:
        st.error("⚠️ Alerta JIT: Nivel Crítico")
        if st.button("🚚 Reabastecer Bolígrafos"):
            st.session_state.boligrafos = 100
            st.rerun()