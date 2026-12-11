import streamlit as st
import sqlite3
from datetime import datetime

# CONFIGURACIÓN
st.set_page_config(
    page_title="Asistente Virtual UTP",
    page_icon="🎓",
    layout="wide"
)

# BASE DE DATOS
def guardar_consulta(pregunta, respuesta):
    conexion = sqlite3.connect("asistente_utp.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS consultas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pregunta TEXT,
            respuesta TEXT,
            fecha TEXT
        )
    """)
    cursor.execute(
        "INSERT INTO consultas (pregunta, respuesta, fecha) VALUES (?, ?, ?)",
        (pregunta, respuesta, datetime.now().strftime("%d/%m/%Y %H:%M"))
    )
    conexion.commit()
    conexion.close()

def obtener_consultas():
    conexion = sqlite3.connect("asistente_utp.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS consultas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pregunta TEXT,
            respuesta TEXT,
            fecha TEXT
        )
    """)
    datos = cursor.execute(
        "SELECT pregunta, respuesta, fecha FROM consultas ORDER BY id DESC"
    ).fetchall()
    conexion.close()
    return datos

# RESPUESTAS DEL ASISTENTE
def responder(pregunta):
    texto = pregunta.lower()

    if any(p in texto for p in ["matrícula", "matricula", "matricular"]):
        return ("📚 **MATRÍCULA**\n\n"
                "Para realizar tu matrícula, revisa el calendario académico, "
                "tus cursos disponibles y las indicaciones del portal oficial "
                "de UTP. Verifica que no tengas pagos o requisitos pendientes.")

    elif any(p in texto for p in ["nota", "notas", "calificación", "calificacion"]):
        return ("📝 **CONSULTA DE NOTAS**\n\n"
                "Puedes revisar tus calificaciones mediante el portal "
                "oficial del estudiante. Ingresa con tu cuenta institucional "
                "y consulta el curso y periodo académico correspondiente.")

    elif any(p in texto for p in ["horario", "clases"]):
        return ("🕒 **HORARIOS**\n\n"
                "Consulta tu horario en el portal del estudiante. "
                "Allí podrás verificar los cursos, horarios y modalidades "
                "que tengas asignados.")

    elif any(p in texto for p in ["traslado", "cambio de carrera"]):
        return ("🔄 **TRASLADO DE CARRERA**\n\n"
                "Para solicitar un traslado, consulta los requisitos "
                "y procedimientos vigentes con el área de atención "
                "al estudiante de UTP.")

    elif any(p in texto for p in ["pago", "pagos", "pensión", "pension"]):
        return ("💳 **PAGOS Y PENSIONES**\n\n"
                "Revisa tus obligaciones y fechas de vencimiento "
                "en los canales oficiales de UTP. Verifica los conceptos "
                "y las opciones de pago habilitadas.")

    elif any(p in texto for p in ["contacto", "ayuda", "asesor"]):
        return ("☎️ **ATENCIÓN AL ESTUDIANTE**\n\n"
                "Para recibir orientación personalizada, utiliza "
                "los canales oficiales de atención de UTP.")

    else:
        return ("🤔 No encontré una respuesta específica para tu consulta. "
                "Puedes intentar con palabras como matrícula, notas, "
                "horarios, traslados o pagos.")

# DISEÑO VISUAL
st.markdown("""
<style>/* MEJORA DE LEGIBILIDAD EN PC Y CELULAR */
.stApp {
    color: #172033 !important;
}

.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stMarkdown {
    color: #172033;
}

.stButton > button {
    background-color: #ffffff !important;
    color: #172033 !important;
    border: 2px solid #cbd5e1 !important;
    font-weight: 700 !important;
}

.stButton > button p {
    color: #172033 !important;
    font-weight: 700 !important;
}

.stTextInput input,
.stChatInput textarea {
    color: #172033 !important;
    background-color: #ffffff !important;
}

.stSidebar,
.stSidebar p,
.stSidebar span,
.stSidebar label {
    color: #ffffff !important;
}

@media (max-width: 768px) {
    .stApp {
        font-size: 17px !important;
    }

    .stApp p,
    .stApp label,
    .stMarkdown {
        font-size: 16px !important;
        line-height: 1.5 !important;
    }

    .stButton > button {
        min-height: 48px !important;
        font-size: 16px !important;
    }
}
.stApp {
    background: linear-gradient(135deg, #eef4ff, #ffffff);
}
.main-title {
    background: linear-gradient(90deg, #B00020, #E31B36);
    padding: 28px;
    border-radius: 18px;
    color: white;
    text-align: center;
}
.main-title h1 {
    color: white;
    margin-bottom: 5px;
}
.info-card {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #dce6f2;
    text-align: center;
}

[data-testid="stMain"] [data-testid="stMarkdownContainer"] p,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] h1,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] h2,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] h3,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] li,
[data-testid="stMain"] label {
    color: #17365D !important;
}


.main-title h1,
.main-title p {
    color: #FFFFFF !important;
}
/* TEXTO VISIBLE EN EL CAMPO DE CONSULTA */
.stTextInput input,
.stChatInput textarea {
    color: #FFFFFF !important;
    background-color: #172B43 !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.stTextInput input::placeholder,
.stChatInput textarea::placeholder {
    color: #DCE6F1 !important;
    opacity: 1 !important;
}
/* TEXTO BLANCO EN EL RECUADRO TU CONSULTA */
[data-testid="stAlert"] {
    background-color: #172B43 !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div,
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)

# MENÚ LATERAL
st.sidebar.image("SAE 2.0 (1).png", width=220)
st.sidebar.title("SAE 2.0")
st.sidebar.caption("Sistema de información estudiantil")
seccion = st.sidebar.radio(
    "MENÚ PRINCIPAL",
    ["🏠 Inicio", "💬 Asistente virtual", "📋 Registro de consultas", "ℹ️ Acerca del proyecto"]
)
st.sidebar.divider()
st.sidebar.info("Prototipo académico demostrativo")

# INICIO
if seccion == "🏠 Inicio":
    st.markdown("""
    <div class="main-title">
        <h1>🎓 SAE 2.0</h1>
        <p>Sistema de atención al estudiante</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.subheader("Bienvenido, estudiante 👋")
    st.write("¿Qué información necesitas consultar hoy?")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="info-card"><h2>📚</h2><b>Matrícula</b><p>Orientación académica</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="info-card"><h2>📝</h2><b>Notas</b><p>Consulta de calificaciones</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="info-card"><h2>🕒</h2><b>Horarios</b><p>Información de clases</p></div>', unsafe_allow_html=True)

    st.write("")
    st.success("Selecciona «Asistente virtual» en el menú para realizar una consulta.")

# CHAT
elif seccion == "💬 Asistente virtual":
    st.title("💬 Asistente virtual")
    st.write("Hola, soy SAE 2.0. Estoy aquí para orientarte con información estudiantil.")

    opciones = {
        "📚 Matrícula": "¿Cómo puedo realizar mi matrícula?",
        "📝 Notas": "¿Dónde puedo consultar mis notas?",
        "🕒 Horarios": "¿Cómo puedo revisar mi horario?",
        "🔄 Traslados": "¿Cómo puedo solicitar un traslado?",
        "💳 Pagos": "¿Dónde consulto mis pagos?"
    }

    columnas = st.columns(5)
    for columna, (nombre, consulta) in zip(columnas, opciones.items()):
        with columna:
            if st.button(nombre, use_container_width=True):
                respuesta = responder(consulta)
                guardar_consulta(consulta, respuesta)
                st.session_state["ultima_respuesta"] = respuesta
                st.session_state["ultima_pregunta"] = consulta

    pregunta = st.chat_input("Escribe aquí tu consulta...")

    if pregunta:
        respuesta = responder(pregunta)
        guardar_consulta(pregunta, respuesta)
        st.session_state["ultima_pregunta"] = pregunta
        st.session_state["ultima_respuesta"] = respuesta

    if "ultima_respuesta" in st.session_state:
        st.markdown("### 👤 Tu consulta")
        st.info(st.session_state["ultima_pregunta"])
        st.markdown("### 🤖 SAE 2.0 responde")
        st.markdown(st.session_state["ultima_respuesta"])

# REGISTRO
elif seccion == "📋 Registro de consultas":
    st.title("📋 Registro de consultas")
    datos = obtener_consultas()
    if datos:
        st.dataframe(
            [{"Pregunta": d[0], "Respuesta": d[1], "Fecha": d[2]} for d in datos],
            use_container_width=True,
            hide_index=True
        )
        st.caption(f"Total de consultas registradas: {len(datos)}")
    else:
        st.info("Todavía no se han registrado consultas.")

# ACERCA DEL PROYECTO
elif seccion == "ℹ️ Acerca del proyecto":
    st.title("ℹ️ Acerca del proyecto")
    st.subheader("Asistente virtual de información y atención al estudiante")
    st.write("""
    Este prototipo busca facilitar el acceso a información académica
    mediante una interfaz sencilla e interactiva.

    **Tecnologías utilizadas:**
    - Python: lógica del asistente.
    - Streamlit: interfaz web.
    - SQLite: almacenamiento de consultas.
    - Pandas: herramienta disponible para el análisis de datos.
    
    **Alcance:** demostración académica con respuestas predefinidas.
    No está conectado a los sistemas internos ni a los datos reales de UTP.
    """)
    st.warning("La información mostrada es referencial. Verifica los procedimientos en los canales oficiales de UTP.")
