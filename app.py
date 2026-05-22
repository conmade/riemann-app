import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# ============================================
# TÍTULO
# ============================================

st.title("Sumas de Riemann")

st.write("Calculadora del área bajo una curva")

# ============================================
# GUÍA
# ============================================

with st.expander("Guía para escribir funciones"):

    st.write("""
    x² → x**2
    
    sen(x) → np.sin(x)
    
    cos(x) → np.cos(x)
    
    √x → np.sqrt(x)
    
    e^x → np.exp(x)
    
    ln(x) → np.log(x)
    """)

# ============================================
# ENTRADAS
# ============================================

funcion = st.text_input(
    "Función en x",
    "x**2"
)

a = st.number_input("Valor de a", value=0.0)

b = st.number_input("Valor de b", value=4.0)

n = st.slider(
    "Número de rectángulos",
    1,
    100,
    10
)

tipo = st.selectbox(
    "Tipo de suma",
    ["izq", "der", "centro"]
)

# ============================================
# FUNCIÓN
# ============================================

def f(x):
    return eval(funcion)

# ============================================
# BOTÓN
# ============================================

if st.button("Calcular"):

    dx = (b - a) / n

    # Puntos
    if tipo == "izq":
        x_i = np.linspace(a, b - dx, n)

    elif tipo == "der":
        x_i = np.linspace(a + dx, b, n)

    else:
        x_i = np.linspace(a + dx/2, b - dx/2, n)

    # Área
    area = 0

    for x in x_i:
        area += f(x) * dx

    st.success(f"Área aproximada = {area}")

    # ============================================
    # GRÁFICA
    # ============================================

    X = np.linspace(a, b, 400)
    Y = f(X)

    fig, ax = plt.subplots(figsize=(10,5))

    ax.fill_between(
        X,
        Y,
        alpha=0.4
    )

    ax.plot(
        X,
        Y,
        linewidth=2
    )

    for x in x_i:

        if tipo == "izq":
            inicio = x

        elif tipo == "der":
            inicio = x - dx

        else:
            inicio = x - dx/2

        ax.bar(
            inicio,
            f(x),
            width=dx,
            align='edge',
            alpha=0.3,
            edgecolor='black'
        )

    ax.grid(True)

    st.pyplot(fig)