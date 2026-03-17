import streamlit as st
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Configuración de página
st.set_page_config(page_title="EmotiFashion", layout="centered")

# ==============================
# ANÁLISIS EMOCIONAL
# ==============================
def detectar_emocion(texto):
    analyzer = SentimentIntensityAnalyzer()
    score = analyzer.polarity_scores(texto)["compound"]

    if score >= 0.6:
        return "Feliz 😄"
    elif score <= -0.6:
        return "Triste 😢"
    elif score < 0:
        return "Estresado 😰"
    else:
        return "Relajado 😌"

# ==============================
# MOTOR DE MODA
# ==============================
def generar_outfit(emocion, ocasion, clima):

    # Colores según emoción
    if "Feliz" in emocion:
        color = "Amarillo / Naranja"
    elif "Triste" in emocion:
        color = "Azul / Gris"
    elif "Estresado" in emocion:
        color = "Verde / Beige"
    else:
        color = "Blanco / Pastel"

    # Outfit según ocasión
    if ocasion == "Fiesta":
        top = "Camisa elegante"
        bottom = "Pantalón ajustado"
        shoes = "Botines"
        extra = "Accesorios llamativos"
    elif ocasion == "Trabajo":
        top = "Blazer formal"
        bottom = "Pantalón clásico"
        shoes = "Zapatos formales"
        extra = "Reloj elegante"
    elif ocasion == "Universidad":
        top = "Hoodie moderno"
        bottom = "Jeans cómodos"
        shoes = "Tenis"
        extra = "Mochila"
    else:
        top = "Camiseta casual"
        bottom = "Jeans"
        shoes = "Sneakers"
        extra = "Gafas de sol"

    return color, top, bottom, shoes, extra

# ==============================
# AVATAR DINÁMICO
# ==============================
def generar_avatar(cabello, contextura, clima):

    # Color ropa
    color_top = "#3498db"
    if clima == "Calor":
        color_top = "#f39c12"
    elif clima == "Frío":
        color_top = "#34495e"

    # Cabello
    color_pelo = "#000"
    if cabello == "Rubio":
        color_pelo = "#d4af37"

    # Tamaño cuerpo
    escala = 1
    if contextura == "Gruesa":
        escala = 1.2
    elif contextura == "Delgada":
        escala = 0.9

    svg = f"""
    <svg width="250" height="420" viewBox="0 0 200 400"
    xmlns="http://www.w3.org/2000/svg"
    style="transform:scale({escala});">

    <!-- Cabeza -->
    <circle cx="100" cy="60" r="30" fill="#F5C4B3"/>

    <!-- Cabello -->
    <ellipse cx="100" cy="40" rx="35" ry="25" fill="{color_pelo}"/>

    <!-- Torso -->
    <rect x="65" y="90" width="70" height="120" rx="20" fill="{color_top}"/>

    <!-- Brazos -->
    <rect x="35" y="100" width="25" height="80" rx="10" fill="#F5C4B3"/>
    <rect x="140" y="100" width="25" height="80" rx="10" fill="#F5C4B3"/>

    <!-- Piernas -->
    <rect x="70" y="210" width="25" height="90" fill="#2c3e50"/>
    <rect x="105" y="210" width="25" height="90" fill="#2c3e50"/>

    <!-- Zapatos -->
    <rect x="65" y="300" width="30" height="10" fill="#000"/>
    <rect x="105" y="300" width="30" height="10" fill="#000"/>

    </svg>
    """

    return svg

# ==============================
# INTERFAZ
# ==============================

st.title("🧠👗 EmotiFashion")
st.markdown("### Tu asesor de moda basado en emociones")

# Formulario
genero = st.selectbox("Género", ["Femenino", "Masculino"])
cabello = st.selectbox("Tipo de cabello", ["Corto", "Largo", "Rubio", "Negro"])
contextura = st.selectbox("Contextura", ["Delgada", "Media", "Gruesa"])
clima = st.selectbox("Clima", ["Frío", "Calor", "Templado"])
ocasion = st.selectbox("Ocasión", ["Fiesta", "Trabajo", "Universidad", "Casual"])

emocion_texto = st.text_area("¿Cómo te sientes hoy?")

# Botón principal
if st.button("✨ Generar Outfit"):

    emocion = detectar_emocion(emocion_texto)

    color, top, bottom, shoes, extra = generar_outfit(emocion, ocasion, clima)

    avatar = generar_avatar(cabello, contextura, clima)

    st.subheader(f"🧠 Emoción detectada: {emocion}")

    st.markdown("## 👤 Tu Avatar")
    st.markdown(avatar, unsafe_allow_html=True)

    st.markdown("## 👗 Outfit recomendado")
    st.write(f"🎨 Colores: {color}")
    st.write(f"👕 Parte superior: {top}")
    st.write(f"👖 Parte inferior: {bottom}")
    st.write(f"👟 Calzado: {shoes}")
    st.write(f"🧥 Accesorios: {extra}")

    st.success("🔥 Outfit generado con IA")