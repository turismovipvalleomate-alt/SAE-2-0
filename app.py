import streamlit as st
import sqlite3
from datetime import datetime

# =========================================================
# SAE 2.0 | Asistente virtual de información y atención
# Prototipo académico demostrativo
# =========================================================

st.set_page_config(
    page_title="SAE 2.0 | Asistente Virtual UTP",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------- BASE DE DATOS -------------------------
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


# ------------------------- RESPUESTAS -------------------------
def responder(pregunta):
    texto = pregunta.lower()

    if any(p in texto for p in ["matrícula", "matricula", "matricular"]):
        return (
            "📚 **MATRÍCULA**\n\n"
            "Para realizar tu matrícula, revisa el calendario académico, "
            "tus cursos disponibles y las indicaciones del portal oficial "
            "de UTP. Verifica que no tengas pagos o requisitos pendientes."
        )

    elif any(p in texto for p in ["nota", "notas", "calificación", "calificacion"]):
        return (
            "📝 **CONSULTA DE NOTAS**\n\n"
            "Puedes revisar tus calificaciones mediante el portal "
            "oficial del estudiante. Ingresa con tu cuenta institucional "
            "y consulta el curso y periodo académico correspondiente."
        )

    elif any(p in texto for p in ["horario", "clases"]):
        return (
            "🕒 **HORARIOS**\n\n"
            "Consulta tu horario en el portal del estudiante. "
            "Allí podrás verificar los cursos, horarios y modalidades "
            "que tengas asignados."
        )

    elif any(p in texto for p in ["traslado", "cambio de carrera"]):
        return (
            "🔄 **TRASLADO DE CARRERA**\n\n"
            "Para solicitar un traslado, consulta los requisitos "
            "y procedimientos vigentes con el área de atención "
            "al estudiante de UTP."
        )

    elif any(p in texto for p in ["pago", "pagos", "pensión", "pension"]):
        return (
            "💳 **PAGOS Y PENSIONES**\n\n"
            "Revisa tus obligaciones y fechas de vencimiento "
            "en los canales oficiales de UTP. Verifica los conceptos "
            "y las opciones de pago habilitadas."
        )

    elif any(p in texto for p in ["contacto", "ayuda", "asesor"]):
        return (
            "☎️ **ATENCIÓN AL ESTUDIANTE**\n\n"
            "Para recibir orientación personalizada, utiliza "
            "los canales oficiales de atención de UTP."
        )

    else:
        return (
            "🤔 No encontré una respuesta específica para tu consulta. "
            "Puedes intentar con palabras como matrícula, notas, "
            "horarios, traslados o pagos."
        )


# ------------------------- ESTILO VISUAL -------------------------
st.markdown("""
<style>
/* PALETA SAE 2.0: NEGRO GRAFITO + ROJO */
:root {
    --sae-bg: #090A0F;
    --sae-panel: #12141D;
    --sae-panel-2: #191C27;
    --sae-red: #E31B36;
    --sae-red-light: #FF5268;
    --sae-text: #F7F7FA;
    --sae-muted: #C3C6D0;
}

/* Fondo general */
.stApp {
    background:
        radial-gradient(ellipse at 78% 4%, rgba(174, 15, 39, .16), transparent 34%),
        radial-gradient(ellipse at 8% 88%, rgba(111, 13, 32, .12), transparent 32%),
        linear-gradient(135deg, #08090E 0%, #10121A 52%, #090A10 100%);
    color: var(--sae-text) !important;
}

/* Texto general y encabezados */
.stApp, .stApp p, .stApp span, .stApp label,
.stApp li, .stApp div, .stApp small,
[data-testid="stMarkdownContainer"] {
    color: var(--sae-text);
}
h1, h2, h3, h4, [data-testid="stHeader"] {
    color: #FFFFFF !important;
}
.stCaption, [data-testid="stCaptionContainer"] {
    color: var(--sae-muted) !important;
}

/* Área principal */
[data-testid="stMain"] {
    background: transparent;
}
.block-container {
    padding-top: 2.2rem;
    padding-bottom: 2.5rem;
    max-width: 1450px;
}

/* Barra superior */
[data-testid="stHeader"] {
    background: rgba(8, 9, 14, .82);
}

/* Menú lateral */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10121A 0%, #090A10 100%);
    border-right: 1px solid rgba(227, 27, 54, .35);
}
[data-testid="stSidebar"] * {
    color: #F7F7FA !important;
}
[data-testid="stSidebar"] [data-testid="stImage"] img {
    border-radius: 14px;
    filter: drop-shadow(0 0 10px rgba(227, 27, 54, .32));
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #C8CBD4 !important;
}

/* Radio del menú lateral */
[data-testid="stSidebar"] [role="radiogroup"] label {
    background: rgba(255,255,255,.035);
    border: 1px solid rgba(255,255,255,.07);
    border-radius: 10px;
    padding: 8px 10px;
    margin: 5px 0;
    transition: all .22s ease;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: rgba(227,27,54,.16);
    border-color: rgba(255,82,104,.75);
    box-shadow: 0 0 15px rgba(227,27,54,.18);
}

/* Encabezado tecnológico */
.sae-hero {
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 26px;
    min-height: 205px;
    padding: 28px 24px;
    margin-bottom: 26px;
    border: 1px solid rgba(255,82,104,.48);
    border-radius: 22px;
    background:
        radial-gradient(circle at 50% 0%, rgba(227,27,54,.22), transparent 48%),
        linear-gradient(115deg, rgba(24,18,27,.98), rgba(12,14,21,.98));
    box-shadow: 0 12px 38px rgba(0,0,0,.30),
                0 0 24px rgba(227,27,54,.12),
                inset 0 0 24px rgba(227,27,54,.045);
}
.sae-hero:before {
    content: "";
    position: absolute;
    width: 240px;
    height: 240px;
    border-radius: 50%;
    right: -85px;
    top: -145px;
    border: 1px solid rgba(255,82,104,.22);
    box-shadow: 0 0 32px rgba(227,27,54,.12);
}
.sae-hero-copy {
    text-align: center;
    position: relative;
    z-index: 2;
}
.sae-hero-copy h1 {
    margin: 0 0 8px 0;
    font-size: clamp(2rem, 4vw, 3rem);
    font-weight: 850;
    letter-spacing: .06em;
    color: #FFFFFF !important;
    text-shadow: 0 0 18px rgba(255,58,82,.40);
}
.sae-hero-copy p {
    margin: 0;
    color: #D9D9E0 !important;
    font-size: 1.02rem;
}

/* Núcleo circular animado propio, no copia de otra interfaz */
.sae-orbit {
    width: 104px;
    height: 104px;
    flex: 0 0 104px;
    position: relative;
    border-radius: 50%;
    display: grid;
    place-items: center;
    background: radial-gradient(circle, rgba(227,27,54,.22), rgba(16,12,20,.2) 65%);
    box-shadow: 0 0 24px rgba(227,27,54,.20), inset 0 0 20px rgba(255,82,104,.10);
}
.sae-orbit:before, .sae-orbit:after {
    content: "";
    position: absolute;
    inset: 3px;
    border-radius: 50%;
    border: 2px solid transparent;
}
.sae-orbit:before {
    border-top-color: #FF5268;
    border-right-color: rgba(255,82,104,.72);
    animation: sae-spin 3.4s linear infinite;
    filter: drop-shadow(0 0 6px #E31B36);
}
.sae-orbit:after {
    inset: 12px;
    border-bottom-color: #B70F2B;
    border-left-color: rgba(255,82,104,.58);
    animation: sae-spin-reverse 4.8s linear infinite;
}
.sae-orbit-core {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    display: grid;
    place-items: center;
    color: #FFFFFF;
    font-size: 25px;
    background: radial-gradient(circle at 35% 30%, #FF7182, #B20E2A 70%);
    box-shadow: 0 0 20px rgba(255,55,83,.65);
    animation: sae-pulse 2.2s ease-in-out infinite;
}
@keyframes sae-spin { to { transform: rotate(360deg); } }
@keyframes sae-spin-reverse { to { transform: rotate(-360deg); } }
@keyframes sae-pulse {
    0%, 100% { transform: scale(.94); box-shadow: 0 0 14px rgba(255,55,83,.45); }
    50% { transform: scale(1.06); box-shadow: 0 0 28px rgba(255,55,83,.78); }
}

/* Tarjetas */
.info-card {
    min-height: 170px;
    padding: 22px 16px;
    text-align: center;
    border-radius: 17px;
    border: 1px solid rgba(255,255,255,.10);
    background: linear-gradient(145deg, rgba(29,31,42,.96), rgba(17,19,27,.98));
    box-shadow: 0 8px 22px rgba(0,0,0,.20);
    transition: transform .24s ease, border-color .24s ease, box-shadow .24s ease;
}
.info-card:hover {
    transform: translateY(-6px);
    border-color: rgba(255,82,104,.88);
    box-shadow: 0 10px 28px rgba(227,27,54,.18), 0 0 18px rgba(227,27,54,.20);
}
.info-card h2 {
    font-size: 2.25rem;
    margin: 0 0 9px 0;
}
.info-card b {
    color: #FFFFFF !important;
    font-size: 1.08rem;
}
.info-card p {
    color: #C9CBD4 !important;
    margin-top: 8px;
}

/* Botones originales con iluminación al pasar el cursor */
.stButton > button {
    min-height: 46px;
    width: 100%;
    color: #FFFFFF !important;
    background: linear-gradient(135deg, #25202A, #171922) !important;
    border: 1px solid rgba(255,82,104,.48) !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    transition: all .22s ease !important;
    box-shadow: 0 4px 14px rgba(0,0,0,.18);
}
.stButton > button p, .stButton > button span {
    color: #FFFFFF !important;
}
.stButton > button:hover {
    color: #FFFFFF !important;
    border-color: #FF5268 !important;
    background: linear-gradient(135deg, #8D1028, #4A101F) !important;
    transform: translateY(-2px);
    box-shadow: 0 0 12px rgba(255,52,81,.42), 0 0 28px rgba(227,27,54,.20);
}
.stButton > button:focus {
    border-color: #FF7182 !important;
    box-shadow: 0 0 0 2px rgba(255,82,104,.22) !important;
}

/* Campo de chat e inputs: texto blanco y fondo oscuro */
.stTextInput input, .stChatInput textarea,
[data-testid="stChatInput"] textarea {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    caret-color: #FF5268 !important;
    background: #191C27 !important;
    border: 1px solid rgba(255,82,104,.45) !important;
    border-radius: 13px !important;
}
.stTextInput input::placeholder, .stChatInput textarea::placeholder,
[data-testid="stChatInput"] textarea::placeholder {
    color: #BFC2CC !important;
    -webkit-text-fill-color: #BFC2CC !important;
    opacity: 1 !important;
}
.stTextInput input:focus, [data-testid="stChatInput"] textarea:focus {
    border-color: #FF5268 !important;
    box-shadow: 0 0 0 1px rgba(255,82,104,.30), 0 0 18px rgba(227,27,54,.18) !important;
}

/* Mensajes, avisos y respuestas */
[data-testid="stAlert"] {
    background: #1A1D28 !important;
    border: 1px solid rgba(255,82,104,.40) !important;
    border-radius: 13px !important;
}
[data-testid="stAlert"] p, [data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #FFFFFF !important;
}
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #E6E7EC !important;
}
[data-testid="stDataFrame"] {
    border: 1px solid rgba(255,82,104,.28);
    border-radius: 12px;
    overflow: hidden;
}

/* Separadores y detalles */
hr {
    border-color: rgba(255,82,104,.24) !important;
}
.stDivider {
    border-color: rgba(255,82,104,.24) !important;
}

/* Pie visual */
.sae-foot {
    text-align: center;
    color: #9FA2AE !important;
    font-size: .82rem;
    padding: 18px 8px 4px;
}

/* Adaptación para celular */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem .85rem 2rem .85rem;
    }
    .sae-hero {
        min-height: auto;
        padding: 23px 14px;
        flex-direction: column;
        gap: 14px;
    }
    .sae-orbit {
        width: 82px;
        height: 82px;
        flex-basis: 82px;
    }
    .sae-orbit-core {
        width: 39px;
        height: 39px;
        font-size: 20px;
    }
    .sae-hero-copy h1 {
        font-size: 1.8rem;
    }
    .sae-hero-copy p {
        font-size: .92rem;
    }
    .info-card {
        min-height: 135px;
        padding: 16px 10px;
    }
    .info-card h2 {
        font-size: 1.8rem;
    }
    .stButton > button {
        min-height: 48px;
        font-size: .92rem !important;
    }
    .stApp p, .stApp label, [data-testid="stMarkdownContainer"] {
        font-size:  .96rem;
        line-height: 1.55;
    }
}

/* Respeta la preferencia del sistema por menos movimiento */
@media (prefers-reduced-motion: reduce) {
    .sae-orbit:before, .sae-orbit:after, .sae-orbit-core {
        animation: none !important;
    }
    .info-card, .stButton > button {
        transition: none !important;
    }
}
</style>
""", unsafe_allow_html=True)



def mostrar_encabezado():
    import base64

    with open("SAE_logo_transparente.png", "rb") as archivo:
        logo = base64.b64encode(archivo.read()).decode()

    st.markdown(f"""
    <style>
    .sae-logo-animado {{
        position: relative;
        width: 190px;
        height: 190px;
        margin: 0 auto;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 50%;
    }}

    .sae-logo-animado::before {{
        content: "";
        position: absolute;
        inset: 0;
        border-radius: 50%;
        background: conic-gradient(
            transparent 0deg,
            #ff1744 80deg,
            #ff526f 140deg,
            transparent 210deg,
            #ff1744 300deg,
            transparent 360deg
        );
        animation: sae-giro 4s linear infinite;
        filter: blur(2px);
    }}

    .sae-logo-animado::after {{
        content: "";
        position: absolute;
        inset: 4px;
        border-radius: 50%;
        background: #0b0b10;
    }}

    .sae-logo-animado img {{
        position: relative;
        z-index: 2;
        width: 155px;
        height: 155px;
        object-fit: contain;
        filter: drop-shadow(0 0 12px rgba(255, 25, 65, 0.75));
        animation: sae-brillo 3s ease-in-out infinite;
    }}

    @keyframes sae-giro {{
        to {{ transform: rotate(360deg); }}
    }}

    @keyframes sae-brillo {{
        0%, 100% {{ filter: drop-shadow(0 0 8px rgba(255, 25, 65, .55)); }}
        50% {{ filter: drop-shadow(0 0 22px rgba(255, 25, 65, .95)); }}
    }}

    .sae-hero-nuevo {{
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 35px;
        padding: 22px;
        border: 1px solid rgba(255, 35, 75, .45);
        border-radius: 22px;
        background: linear-gradient(120deg, #100b10, #1b1019, #09090d);
        box-shadow: 0 0 25px rgba(255, 20, 60, .12);
    }}

    .sae-hero-nuevo h1 {{
        color: white;
        font-size: 42px;
        margin: 0;
        text-shadow: 0 0 15px rgba(255, 35, 75, .45);
    }}

    .sae-hero-nuevo p {{
        color: #d0c5cc;
        font-size: 17px;
        margin-top: 8px;
    }}
    </style>

    <div class="sae-hero-nuevo">
        <div class="sae-logo-animado">
            <img src="data:image/png;base64,{logo}">
        </div>
        <div>
            <h1>SAE 2.0</h1>
            <p>Sistema de Atención al Estudiante</p>
        </div>
    </div>
    """, unsafe_allow_html=True)



# ------------------------- MENÚ LATERAL -------------------------
st.sidebar.image("SAE_logo_transparente.png", width=220)
st.sidebar.title("SAE 2.0")
st.sidebar.caption("Sistema de información estudiantil")

def ir_al_asistente(consulta):
    st.session_state["menu_principal"] = "💬 Asistente virtual"
    st.session_state["consulta_desde_inicio"] = consulta

section = st.sidebar.radio(
    "MENÚ PRINCIPAL",
    ["🏠 Inicio", "💬 Asistente virtual", "📋 Registro de Consultas", "ℹ️ Acerca del Proyecto"],
    key="menu_principal"
)
st.sidebar.divider()
st.sidebar.info("Prototipo Académico Demostrativo - TIC´S")


# ------------------------- INICIO -------------------------
if section == "🏠 Inicio":
    mostrar_encabezado()
    st.subheader("Bienvenido!👋")
    st.write("¿Qué información necesitas consultar hoy?")

   
    if section == "🏠 Inicio":
        mostrar_encabezado()
        st.subheader("Bienvenido. 👋")

        st.markdown("### ¿Qué información necesitas consultar hoy?")
        st.write("Selecciona una opción para ingresar directamente al asistente virtual.")

        opciones_inicio = [
            ("📚 Matrícula", "¿Cómo puedo realizar mi matrícula?"),
            ("📝 Notas", "¿Dónde puedo consultar mis notas?"),
            ("🕒 Horarios", "¿Cómo puedo revisar mi horario?"),
            ("🔄 Traslados", "¿Cómo puedo solicitar un traslado?"),
            ("💳 Pagos", "¿Dónde consulto mis pagos?")
        ]

        columnas = st.columns(5)

        for columna, (nombre, consulta) in zip(columnas, opciones_inicio):
            with columna:
                st.button(
                    nombre,
                    use_container_width=True,
                    on_click=ir_al_asistente,
                    args=(consulta,)
                )

        )

    st.write("")
    st.success("Selecciona «Asistente virtual» en el menú para realizar una consulta.")


# ------------------------- ASISTENTE VIRTUAL -------------------------
elif section == "💬 Asistente Virtual":
    mostrar_encabezado()
    st.subheader("💬 Asistente virtual")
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


# ------------------------- REGISTRO -------------------------
elif section == "📋 Registro de Consultas":
    mostrar_encabezado()
    st.subheader("📋 Registro de Consultas")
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


# ------------------------- ACERCA DEL PROYECTO -------------------------
elif section == "ℹ️ Acerca del proyecto":
    mostrar_encabezado()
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
    st.warning(
        "La información mostrada es referencial. Verifica los procedimientos "
        "en los canales oficiales de UTP."
    )

st.markdown(
    '<div class="sae-foot">SAE 2.0 · Prototipo académico demostrativo</div>',
    unsafe_allow_html=True
)
