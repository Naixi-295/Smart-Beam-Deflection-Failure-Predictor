import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Smart Beam Analyzer",
    page_icon="⚙️",
    layout="wide"
)

# -------------------- CUSTOM CSS (Aesthetic Theme) --------------------
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        color: white;
    }
    .main {
        background-color: rgba(0,0,0,0.3);
        padding: 20px;
        border-radius: 15px;
    }
    h1, h2, h3 {
        text-align: center;
        color: #00FFD1;
    }
    .stButton>button {
        background-color: #00FFD1;
        color: black;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------- TITLE --------------------
st.title("⚙️ Smart Beam Deflection & Safety Predictor")

st.markdown("### 📊 Analyze beam behavior in real-time with safety insights")

# -------------------- INPUTS --------------------
st.sidebar.header("🔧 Input Parameters")

L = st.sidebar.slider("Beam Length (m)", 1.0, 10.0, 5.0)
P = st.sidebar.slider("Load (N)", 100.0, 5000.0, 1000.0)
E = st.sidebar.selectbox("Material", ["Steel", "Aluminum", "Concrete"])
I = st.sidebar.slider("Moment of Inertia (m⁴)", 1e-6, 1e-3, 1e-5)

# Material properties
if E == "Steel":
    E_val = 200e9
elif E == "Aluminum":
    E_val = 70e9
else:
    E_val = 25e9

# -------------------- CALCULATIONS --------------------
x = np.linspace(0, L, 100)

# Simply supported beam with central load
deflection = (P * x * (L**3 - 2*L*x**2 + x**3)) / (48 * E_val * I)

max_deflection = np.max(deflection)

# Simple stress estimation
stress = (P * L) / (4 * I)

# Factor of Safety (simplified)
yield_strength = 250e6  # assume steel default
fos = yield_strength / stress

# -------------------- SAFETY STATUS --------------------
if fos > 2:
    safety_status = "✅ SAFE"
    color = "green"
elif fos > 1:
    safety_status = "⚠️ WARNING"
    color = "orange"
else:
    safety_status = "❌ FAILURE"
    color = "red"

# -------------------- OUTPUT --------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📉 Deflection Graph")
    fig, ax = plt.subplots()
    ax.plot(x, deflection)
    ax.set_xlabel("Beam Length (m)")
    ax.set_ylabel("Deflection (m)")
    ax.grid()
    st.pyplot(fig)

with col2:
    st.subheader("📊 Results")
    st.metric("Max Deflection (m)", f"{max_deflection:.6e}")
    st.metric("Factor of Safety", f"{fos:.2f}")

    st.markdown(f"<h3 style='color:{color};'>{safety_status}</h3>", unsafe_allow_html=True)

# -------------------- FOOTER --------------------
st.markdown("---")
st.markdown("💡 Developed for Structural Safety Analysis | BSc Mechanical Engineering Project")
