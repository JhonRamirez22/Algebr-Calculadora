import streamlit as st
import numpy as np
from fractions import Fraction
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Configuración de la página
st.set_page_config(
    page_title="Calculadora de Matrices y Vectores",
    page_icon="🧮",
    layout="wide"
)

# CSS personalizado
st.markdown("""
<style>
    .main {background-color: #f5f7fa;}
    h1 {
        color: #2c3e50;
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 30px;
    }
    h2 {color: #3498db; border-bottom: 3px solid #3498db; padding-bottom: 10px;}
    h3 {color: #2c3e50;}
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 10px;
        font-weight: bold;
        border-radius: 5px;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.3);
    }
    .resultado-box {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin-top: 20px;
    }
    .metric-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown("<h1>🧮 Calculadora de Matrices y Vectores</h1>", unsafe_allow_html=True)

# Crear pestañas
tab1, tab2 = st.tabs(["📊 MATRICES", "📐 VECTORES"])

# ==================== PESTAÑA MATRICES ====================
with tab1:
    st.markdown("## Operaciones con Matrices")
    
    # Sección de entrada de matrices
    col_config1, col_config2 = st.columns(2)
    
    with col_config1:
        st.markdown("### 🔴 Configuración Matriz A")
        filas_a = st.number_input("Número de filas A", 1, 10, 3, key="fa")
        cols_a = st.number_input("Número de columnas A", 1, 10, 3, key="ca")
    
    with col_config2:
        st.markdown("### 🟢 Configuración Matriz B")
        filas_b = st.number_input("Número de filas B", 1, 10, 3, key="fb")
        cols_b = st.number_input("Número de columnas B", 1, 10, 3, key="cb")
    
    st.markdown("---")
    
    # Entrada de matrices
    col_matriz1, col_matriz2 = st.columns(2)
    
    with col_matriz1:
        st.markdown("### 🔴 Matriz A")
        st.caption("Puedes usar fracciones como 1/3, 5/2, etc.")
        
        matriz_a = []
        for i in range(int(filas_a)):
            cols = st.columns(int(cols_a))
            fila = []
            for j, col in enumerate(cols):
                val = col.text_input(
                    f"A[{i},{j}]",
                    value="1" if i == j else "0",
                    key=f"a_{i}_{j}",
                    label_visibility="collapsed"
                )
                try:
                    if '/' in val:
                        fila.append(float(Fraction(val)))
                    else:
                        fila.append(float(val))
                except:
                    fila.append(0.0)
            matriz_a.append(fila)
        
        A = np.array(matriz_a)
        with st.expander("Ver Matriz A"):
            st.dataframe(A, use_container_width=True)
    
    with col_matriz2:
        st.markdown("### 🟢 Matriz B")
        st.caption("Puedes usar fracciones como 1/3, 5/2, etc.")
        
        matriz_b = []
        for i in range(int(filas_b)):
            cols = st.columns(int(cols_b))
            fila = []
            for j, col in enumerate(cols):
                val = col.text_input(
                    f"B[{i},{j}]",
                    value="1" if i == j else "0",
                    key=f"b_{i}_{j}",
                    label_visibility="collapsed"
                )
                try:
                    if '/' in val:
                        fila.append(float(Fraction(val)))
                    else:
                        fila.append(float(val))
                except:
                    fila.append(0.0)
            matriz_b.append(fila)
        
        B = np.array(matriz_b)
        with st.expander("Ver Matriz B"):
            st.dataframe(B, use_container_width=True)
    
    st.markdown("---")
    
    # Operaciones básicas
    st.markdown("### Operaciones Básicas")
    col_op1, col_op2, col_op3, col_op4, col_op5 = st.columns(5)
    
    resultado_matriz = None
    nombre_operacion = ""
    
    with col_op1:
        if st.button("➕ A + B", key="suma_mat"):
            if A.shape == B.shape:
                resultado_matriz = A + B
                nombre_operacion = "A + B"
            else:
                st.error("Matrices con diferente tamaño")
    
    with col_op2:
        if st.button("➖ A - B", key="resta_mat"):
            if A.shape == B.shape:
                resultado_matriz = A - B
                nombre_operacion = "A - B"
            else:
                st.error("Matrices con diferente tamaño")
    
    with col_op3:
        if st.button("✖️ A × B", key="mult_mat"):
            if A.shape[1] == B.shape[0]:
                resultado_matriz = np.dot(A, B)
                nombre_operacion = "A × B"
            else:
                st.error(f"Incompatible: cols(A)={A.shape[1]} ≠ filas(B)={B.shape[0]}")
    
    with col_op4:
        escalar = st.number_input("Escalar", value=2.0, key="escalar_val")
        if st.button("📈 A × Escalar", key="escalar_mat"):
            resultado_matriz = A * escalar
            nombre_operacion = f"A × {escalar}"
    
    with col_op5:
        if st.button("🔄 B × Escalar", key="escalar_mat_b"):
            resultado_matriz = B * escalar
            nombre_operacion = f"B × {escalar}"
    
    # Mostrar resultado de operaciones básicas
    if resultado_matriz is not None:
        st.markdown("### 📊 Resultado")
        st.success(f"**{nombre_operacion}**")
        st.dataframe(resultado_matriz, use_container_width=True)
    
    st.markdown("---")
    
    # Operaciones avanzadas
    st.markdown("### Operaciones Avanzadas")
    
    col_adv1, col_adv2 = st.columns(2)
    
    with col_adv1:
        st.markdown("#### Operaciones sobre Matriz A")
        
        col_a1, col_a2, col_a3 = st.columns(3)
        
        with col_a1:
            if st.button("🔢 Determinante", key="det_a"):
                if A.shape[0] == A.shape[1]:
                    det = np.linalg.det(A)
                    st.success(f"**det(A) = {det:.6f}**")
                else:
                    st.error("Requiere matriz cuadrada")
            
            if st.button("🎯 Traza", key="traza_a"):
                if A.shape[0] == A.shape[1]:
                    traza = np.trace(A)
                    st.success(f"**tr(A) = {traza:.6f}**")
                else:
                    st.error("Requiere matriz cuadrada")
        
        with col_a2:
            if st.button("🔄 Inversa", key="inv_a"):
                if A.shape[0] == A.shape[1]:
                    try:
                        inv = np.linalg.inv(A)
                        st.success("**A⁻¹:**")
                        st.dataframe(inv, use_container_width=True)
                    except:
                        st.error("Matriz singular (no invertible)")
                else:
                    st.error("Requiere matriz cuadrada")
            
            if st.button("📊 Rango", key="rango_a"):
                rango = np.linalg.matrix_rank(A)
                st.success(f"**rango(A) = {rango}**")
        
        with col_a3:
            if st.button("↔️ Transpuesta", key="trans_a"):
                trans = A.T
                st.success("**Aᵀ:**")
                st.dataframe(trans, use_container_width=True)
            
            if st.button("🔸 Adjunta", key="adj_a"):
                if A.shape[0] == A.shape[1]:
                    try:
                        det = np.linalg.det(A)
                        if abs(det) > 1e-10:
                            inv = np.linalg.inv(A)
                            adj = det * inv.T
                            st.success("**adj(A):**")
                            st.dataframe(adj, use_container_width=True)
                        else:
                            st.error("Determinante = 0")
                    except:
                        st.error("Error calculando adjunta")
                else:
                    st.error("Requiere matriz cuadrada")
    
    with col_adv2:
        st.markdown("#### Operaciones sobre Matriz B")
        
        col_b1, col_b2, col_b3 = st.columns(3)
        
        with col_b1:
            if st.button("🔢 Determinante", key="det_b"):
                if B.shape[0] == B.shape[1]:
                    det = np.linalg.det(B)
                    st.success(f"**det(B) = {det:.6f}**")
                else:
                    st.error("Requiere matriz cuadrada")
            
            if st.button("🎯 Traza", key="traza_b"):
                if B.shape[0] == B.shape[1]:
                    traza = np.trace(B)
                    st.success(f"**tr(B) = {traza:.6f}**")
                else:
                    st.error("Requiere matriz cuadrada")
        
        with col_b2:
            if st.button("🔄 Inversa", key="inv_b"):
                if B.shape[0] == B.shape[1]:
                    try:
                        inv = np.linalg.inv(B)
                        st.success("**B⁻¹:**")
                        st.dataframe(inv, use_container_width=True)
                    except:
                        st.error("Matriz singular (no invertible)")
                else:
                    st.error("Requiere matriz cuadrada")
            
            if st.button("📊 Rango", key="rango_b"):
                rango = np.linalg.matrix_rank(B)
                st.success(f"**rango(B) = {rango}**")
        
        with col_b3:
            if st.button("↔️ Transpuesta", key="trans_b"):
                trans = B.T
                st.success("**Bᵀ:**")
                st.dataframe(trans, use_container_width=True)
            
            if st.button("🔸 Adjunta", key="adj_b"):
                if B.shape[0] == B.shape[1]:
                    try:
                        det = np.linalg.det(B)
                        if abs(det) > 1e-10:
                            inv = np.linalg.inv(B)
                            adj = det * inv.T
                            st.success("**adj(B):**")
                            st.dataframe(adj, use_container_width=True)
                        else:
                            st.error("Determinante = 0")
                    except:
                        st.error("Error calculando adjunta")
                else:
                    st.error("Requiere matriz cuadrada")

# ==================== PESTAÑA VECTORES ====================
with tab2:
    st.markdown("## Operaciones con Vectores")
    
    col_main1, col_main2 = st.columns([1, 1])
    
    # Configuración de vectores
    with col_main1:
        st.markdown("### Entrada de Vectores")
        
        # Vector A
        st.markdown("#### 🔴 Vector A")
        dim_a = st.number_input("Dimensión Vector A", 2, 10, 3, key="dim_va")
        
        cols_va = st.columns(int(dim_a))
        labels = ['x', 'y', 'z', 'w', 'u', 'v', 't', 's', 'r', 'q']
        vector_a = []
        
        for i, col in enumerate(cols_va):
            label = labels[i] if i < len(labels) else str(i)
            val = col.text_input(
                label,
                value="1" if i < 3 else "0",
                key=f"va_{i}"
            )
            try:
                if '/' in val:
                    vector_a.append(float(Fraction(val)))
                else:
                    vector_a.append(float(val))
            except:
                vector_a.append(0.0)
        
        VA = np.array(vector_a)
        st.info(f"**A =** {VA}")
        
        st.markdown("---")
        
        # Vector B
        st.markdown("#### 🟢 Vector B")
        dim_b = st.number_input("Dimensión Vector B", 2, 10, 3, key="dim_vb")
        
        cols_vb = st.columns(int(dim_b))
        vector_b = []
        
        for i, col in enumerate(cols_vb):
            label = labels[i] if i < len(labels) else str(i)
            val = col.text_input(
                label,
                value="1" if i < 3 else "0",
                key=f"vb_{i}"
            )
            try:
                if '/' in val:
                    vector_b.append(float(Fraction(val)))
                else:
                    vector_b.append(float(val))
            except:
                vector_b.append(0.0)
        
        VB = np.array(vector_b)
        st.info(f"**B =** {VB}")
        
        st.markdown("---")
        
        # Operaciones
        st.markdown("### Operaciones")
        
        col_op_v1, col_op_v2 = st.columns(2)
        
        resultado_vec = None
        vectores_graficar = []
        nombres_vectores = []
        colores_vectores = []
        info_adicional = ""
        
        with col_op_v1:
            if st.button("➕ A + B", key="suma_vec", use_container_width=True):
                if len(VA) == len(VB):
                    resultado_vec = VA + VB
                    st.success(f"**A + B =** {resultado_vec}")
                    vectores_graficar = [VA, VB, resultado_vec]
                    nombres_vectores = ['Vector A', 'Vector B', 'A + B']
                    colores_vectores = ['red', 'green', 'blue']
                else:
                    st.error("Vectores deben tener la misma dimensión")
            
            if st.button("➖ A - B", key="resta_vec", use_container_width=True):
                if len(VA) == len(VB):
                    resultado_vec = VA - VB
                    st.success(f"**A - B =** {resultado_vec}")
                    vectores_graficar = [VA, VB, resultado_vec]
                    nombres_vectores = ['Vector A', 'Vector B', 'A - B']
                    colores_vectores = ['red', 'green', 'orange']
                else:
                    st.error("Vectores deben tener la misma dimensión")
            
            if st.button("• A · B (Prod. Escalar)", key="dot_vec", use_container_width=True):
                if len(VA) == len(VB):
                    prod = np.dot(VA, VB)
                    st.success(f"**A · B = {prod:.6f}**")
                    vectores_graficar = [VA, VB]
                    nombres_vectores = ['Vector A', 'Vector B']
                    colores_vectores = ['red', 'green']
                    info_adicional = f"Producto escalar: {prod:.6f}"
                else:
                    st.error("Vectores deben tener la misma dimensión")
            
            if st.button("✖️ A × B (Prod. Cruz)", key="cross_vec", use_container_width=True):
                if len(VA) == 3 and len(VB) == 3:
                    resultado_vec = np.cross(VA, VB)
                    mag = np.linalg.norm(resultado_vec)
                    st.success(f"**A × B =** {resultado_vec}")
                    st.info(f"**||A × B|| = {mag:.6f}**")
                    vectores_graficar = [VA, VB, resultado_vec]
                    nombres_vectores = ['Vector A', 'Vector B', 'A × B']
                    colores_vectores = ['red', 'green', 'purple']
                else:
                    st.error("Producto cruz requiere vectores 3D")
            
            if st.button("📏 ||A|| Magnitud A", key="mag_a", use_container_width=True):
                mag = np.linalg.norm(VA)
                st.success(f"**||A|| = {mag:.6f}**")
                vectores_graficar = [VA]
                nombres_vectores = ['Vector A']
                colores_vectores = ['red']
                info_adicional = f"Magnitud: {mag:.6f}"
        
        with col_op_v2:
            if st.button("📏 ||B|| Magnitud B", key="mag_b", use_container_width=True):
                mag = np.linalg.norm(VB)
                st.success(f"**||B|| = {mag:.6f}**")
                vectores_graficar = [VB]
                nombres_vectores = ['Vector B']
                colores_vectores = ['green']
                info_adicional = f"Magnitud: {mag:.6f}"
            
            if st.button("🎯 Normalizar A", key="norm_a", use_container_width=True):
                mag = np.linalg.norm(VA)
                if mag > 1e-10:
                    resultado_vec = VA / mag
                    st.success(f"**A_norm =** {resultado_vec}")
                    st.info(f"**||A_norm|| = {np.linalg.norm(resultado_vec):.6f}**")
                    vectores_graficar = [VA, resultado_vec]
                    nombres_vectores = ['Vector A', 'A normalizado']
                    colores_vectores = ['red', 'cyan']
                else:
                    st.error("No se puede normalizar vector nulo")
            
            if st.button("🎯 Normalizar B", key="norm_b", use_container_width=True):
                mag = np.linalg.norm(VB)
                if mag > 1e-10:
                    resultado_vec = VB / mag
                    st.success(f"**B_norm =** {resultado_vec}")
                    st.info(f"**||B_norm|| = {np.linalg.norm(resultado_vec):.6f}**")
                    vectores_graficar = [VB, resultado_vec]
                    nombres_vectores = ['Vector B', 'B normalizado']
                    colores_vectores = ['green', 'yellow']
                else:
                    st.error("No se puede normalizar vector nulo")
            
            if st.button("📐 Ángulo entre A y B", key="angle", use_container_width=True):
                if len(VA) == len(VB):
                    mag_a = np.linalg.norm(VA)
                    mag_b = np.linalg.norm(VB)
                    if mag_a > 1e-10 and mag_b > 1e-10:
                        cos_theta = np.dot(VA, VB) / (mag_a * mag_b)
                        cos_theta = np.clip(cos_theta, -1, 1)
                        angulo_rad = np.arccos(cos_theta)
                        angulo_deg = np.degrees(angulo_rad)
                        st.success(f"**θ = {angulo_rad:.6f} rad**")
                        st.info(f"**θ = {angulo_deg:.6f}°**")
                        vectores_graficar = [VA, VB]
                        nombres_vectores = ['Vector A', 'Vector B']
                        colores_vectores = ['red', 'green']
                        info_adicional = f"Ángulo: {angulo_deg:.2f}°"
                    else:
                        st.error("No se puede calcular con vectores nulos")
                else:
                    st.error("Vectores deben tener la misma dimensión")
            
            if st.button("📍 Proyección A sobre B", key="proj", use_container_width=True):
                if len(VA) == len(VB):
                    mag_b_sq = np.dot(VB, VB)
                    if mag_b_sq > 1e-10:
                        resultado_vec = (np.dot(VA, VB) / mag_b_sq) * VB
                        st.success(f"**proj_B(A) =** {resultado_vec}")
                        vectores_graficar = [VA, VB, resultado_vec]
                        nombres_vectores = ['Vector A', 'Vector B', 'Proyección']
                        colores_vectores = ['red', 'green', 'magenta']
                    else:
                        st.error("No se puede proyectar sobre vector nulo")
                else:
                    st.error("Vectores deben tener la misma dimensión")
    
    # Visualización
    with col_main2:
        st.markdown("### 📊 Visualización Gráfica")
        
        if vectores_graficar:
            dim = len(vectores_graficar[0])
            
            if dim == 2:
                # Gráfica 2D
                fig = go.Figure()
                
                for vec, nombre, color in zip(vectores_graficar, nombres_vectores, colores_vectores):
                    fig.add_trace(go.Scatter(
                        x=[0, vec[0]],
                        y=[0, vec[1]],
                        mode='lines+markers+text',
                        name=nombre,
                        line=dict(color=color, width=4),
                        marker=dict(size=[0, 12]),
                        text=['', nombre],
                        textposition='top center'
                    ))
                
                max_val = max([max(abs(v[0]), abs(v[1])) for v in vectores_graficar]) * 1.5
                
                fig.update_layout(
                    xaxis=dict(
                        range=[-max_val, max_val],
                        zeroline=True,
                        zerolinewidth=2,
                        zerolinecolor='black',
                        gridcolor='lightgray'
                    ),
                    yaxis=dict(
                        range=[-max_val, max_val],
                        zeroline=True,
                        zerolinewidth=2,
                        zerolinecolor='black',
                        gridcolor='lightgray'
                    ),
                    plot_bgcolor='white',
                    width=700,
                    height=700,
                    showlegend=True,
                    title="Representación Vectorial 2D",
                    hovermode='closest'
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            elif dim >= 3:
                # Gráfica 3D
                fig = go.Figure()
                
                for vec, nombre, color in zip(vectores_graficar, nombres_vectores, colores_vectores):
                    v = vec[:3]
                    fig.add_trace(go.Scatter3d(
                        x=[0, v[0]],
                        y=[0, v[1]],
                        z=[0, v[2]],
                        mode='lines+markers+text',
                        name=nombre,
                        line=dict(color=color, width=8),
                        marker=dict(size=[0, 10]),
                        text=['', nombre],
                        textposition='top center'
                    ))
                
                max_val = max([max(abs(v[0]), abs(v[1]), abs(v[2])) for v in vectores_graficar]) * 1.5
                
                fig.update_layout(
                    scene=dict(
                        xaxis=dict(range=[-max_val, max_val], gridcolor='lightgray'),
                        yaxis=dict(range=[-max_val, max_val], gridcolor='lightgray'),
                        zaxis=dict(range=[-max_val, max_val], gridcolor='lightgray'),
                        bgcolor='white'
                    ),
                    width=700,
                    height=700,
                    showlegend=True,
                    title="Representación Vectorial 3D"
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            if info_adicional:
                st.info(info_adicional)
        else:
            st.info("👆 Realiza una operación para ver la visualización gráfica")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #7f8c8d; padding: 20px;'>
    <p>💻 <b>Calculadora de Matrices y Vectores</b> | Proyecto Ecuaciones Diferenciales</p>
    <p>Desarrollado con Streamlit 🎈 | Soporta fracciones y operaciones avanzadas</p>
</div>
""", unsafe_allow_html=True)
