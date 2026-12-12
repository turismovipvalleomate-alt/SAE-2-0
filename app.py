import streamlit as st
import sqlite3
import os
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

# ================= EFECTOS VISUALES SAE 2.0 =================
st.markdown("""
<style>
@keyframes brilloLogo {
    0%, 100% {
        filter: drop-shadow(0 0 5px #ff1744);
        transform: scale(1);
    }
    50% {
        filter: drop-shadow(0 0 20px #ff1744)
                drop-shadow(0 0 12px #168bff);
        transform: scale(1.025);
    }
}

@keyframes giroAnillo {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes resplandor {
    0%, 100% { box-shadow: 0 0 5px #ff174455; }
    50% { box-shadow: 0 0 18px #ff1744aa, 0 0 28px #168bff55; }
}

@keyframes entrada {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Fondo tecnológico */
.stApp {
    background:
        radial-gradient(ellipse at 85% 5%, #40102055, transparent 40%),
        radial-gradient(ellipse at 10% 80%, #10294b44, transparent 40%),
        #080910;
}

/* Brillo animado en los logos */
div[data-testid="stImage"] img {
    animation: brilloLogo 4s ease-in-out infinite;
    transition: all .3s ease;
}

/* Anillo giratorio alrededor del logo lateral */
div[data-testid="stSidebar"] div[data-testid="stImage"] {
    position: relative;
    isolation: isolate;
}

div[data-testid="stSidebar"] div[data-testid="stImage"]::before {
    content: "";
    position: absolute;
    inset: -9px;
    border: 2px solid transparent;
    border-top-color: #ff1744;
    border-right-color: #168bff;
    border-radius: 50%;
    animation: giroAnillo 4s linear infinite;
    pointer-events: none;
    z-index: 2;
}

/* Tarjetas con brillo */
div[data-testid="stMetric"],
div[data-testid="stVerticalBlockBorderWrapper"] {
    border: 1px solid #a51d48;
    border-radius: 15px;
    transition: all .3s ease;
}

div[data-testid="stMetric"]:hover,
div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 0 18px #ff174466;
    border-color: #ff456d;
}

/* Botones tecnológicos */
.stButton > button {
    border: 1px solid #d52b58;
    border-radius: 12px;
    background: linear-gradient(120deg, #191a27, #301020);
    color: white;
    transition: all .25s ease;
}

.stButton > button:hover {
    border-color: #ff456d;
    color: white;
    box-shadow: 0 0 16px #ff174477;
    transform: translateY(-2px);
}

/* Aparición suave del contenido */
section.main > div {
    animation: entrada .7s ease-out;
}

/* Panel lateral */
section[data-testid="stSidebar"] {
    border-right: 1px solid #a51d48;
}
</style>
""", unsafe_allow_html=True)
# ============================================================

DB_NAME = "asistente_utp.db"

# ------------------------- DATOS DEMOSTRATIVOS -------------------------
# Catálogo ilustrativo. No representa necesariamente la oferta oficial vigente.
CATALOGO = {
    "Administración de Empresas": {
        "descripcion": "Formación en gestión, planificación, liderazgo y toma de decisiones.",
        "cursos": {
            1: ["Introducción a la Administración", "Matemática Básica", "Comunicación", "Herramientas Informáticas"],
            2: ["Contabilidad General", "Economía General", "Estadística Descriptiva", "Comportamiento Organizacional"],
            3: ["Marketing", "Costos y Presupuestos", "Gestión del Talento Humano", "Microeconomía"],
            4: ["Finanzas", "Investigación de Mercados", "Gestión de Operaciones", "Macroeconomía"]
        }
    },
    "Ingeniería de Sistemas e Informática": {
        "descripcion": "Formación en programación, sistemas, datos y soluciones tecnológicas.",
        "cursos": {
            1: ["Fundamentos de Programación", "Matemática Básica", "Comunicación", "Introducción a la Ingeniería"],
            2: ["Programación I", "Matemática Discreta", "Estadística", "Arquitectura de Computadoras"],
            3: ["Programación II", "Bases de Datos", "Estructuras de Datos", "Cálculo"],
            4: ["Desarrollo Web", "Sistemas Operativos", "Análisis de Sistemas", "Redes de Computadoras"]
        }
    },
    "Ingeniería Industrial": {
        "descripcion": "Formación en procesos, productividad, calidad y gestión de operaciones.",
        "cursos": {
            1: ["Introducción a la Ingeniería", "Matemática Básica", "Comunicación", "Química General"],
            2: ["Estadística", "Dibujo Técnico", "Física I", "Economía General"],
            3: ["Procesos Industriales", "Investigación de Operaciones", "Costos", "Cálculo"],
            4: ["Gestión de Calidad", "Seguridad Industrial", "Logística", "Planeamiento"]
        }
    },
    "Contabilidad": {
        "descripcion": "Formación en información financiera, tributación, auditoría y costos.",
        "cursos": {
            1: ["Fundamentos de Contabilidad", "Matemática Básica", "Comunicación", "Economía General"],
            2: ["Contabilidad Financiera", "Estadística", "Derecho Empresarial", "Administración"],
            3: ["Tributación I", "Costos I", "Contabilidad Intermedia", "Finanzas"],
            4: ["Auditoría", "Tributación II", "Análisis Financiero", "Contabilidad de Gestión"]
        }
    },
    "Psicología": {
        "descripcion": "Formación en procesos psicológicos, desarrollo humano e investigación.",
        "cursos": {
            1: ["Introducción a la Psicología", "Comunicación", "Biología", "Métodos de Estudio"],
            2: ["Psicología del Desarrollo", "Estadística", "Procesos Cognitivos", "Bases Biológicas"],
            3: ["Psicología Social", "Psicología de la Personalidad", "Psicometría", "Investigación I"],
            4: ["Psicología Educativa", "Psicopatología", "Entrevista Psicológica", "Investigación II"]
        }
    }
}

TURNOS = {
    "Mañana": [
        ("07:00 - 08:30", "Bloque 1"),
        ("08:40 - 10:10", "Bloque 2"),
        ("10:20 - 11:50", "Bloque 3"),
    ],
    "Tarde": [
        ("13:00 - 14:30", "Bloque 1"),
        ("14:40 - 16:10", "Bloque 2"),
        ("16:20 - 17:50", "Bloque 3"),
    ],
    "Noche": [
        ("18:30 - 20:00", "Bloque 1"),
        ("20:10 - 21:40", "Bloque 2"),
        ("21:50 - 23:00", "Bloque 3"),
    ]
}

DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"]

# ------------------------- BASE DE DATOS -------------------------
def conectar():
    return sqlite3.connect(DB_NAME)

def inicializar_bd():
    with conectar() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS consultas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pregunta TEXT NOT NULL,
                respuesta TEXT NOT NULL,
                fecha TEXT NOT NULL
            )
        """)
        con.execute("""
            CREATE TABLE IF NOT EXISTS matriculas_demo (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                estudiante TEXT,
                carrera TEXT,
                ciclo INTEGER,
                turno TEXT,
                cursos TEXT,
                fecha TEXT
            )
        """)

def guardar_consulta(pregunta, respuesta):
    with conectar() as con:
        con.execute(
            "INSERT INTO consultas (pregunta, respuesta, fecha) VALUES (?, ?, ?)",
            (pregunta, respuesta, datetime.now().strftime("%d/%m/%Y %H:%M"))
        )

def obtener_consultas():
    with conectar() as con:
        return con.execute(
            "SELECT pregunta, respuesta, fecha FROM consultas ORDER BY id DESC"
        ).fetchall()

def guardar_matricula(estudiante, carrera, ciclo, turno, cursos):
    with conectar() as con:
        con.execute(
            """INSERT INTO matriculas_demo
            (estudiante, carrera, ciclo, turno, cursos, fecha)
            VALUES (?, ?, ?, ?, ?, ?)""",
            (estudiante, carrera, ciclo, turno, ", ".join(cursos),
             datetime.now().strftime("%d/%m/%Y %H:%M"))
        )

def obtener_matriculas():
    with conectar() as con:
        return con.execute(
            """SELECT estudiante, carrera, ciclo, turno, cursos, fecha
            FROM matriculas_demo ORDER BY id DESC"""
        ).fetchall()

inicializar_bd()

# ------------------------- RESPUESTAS DEL ASISTENTE -------------------------
def responder(pregunta):
    texto = pregunta.lower()

    if any(p in texto for p in ["matrícula", "matricula", "matricular", "inscribir"]):
        return (
            "📚 **MATRÍCULA**\n\n"
            "En este prototipo puedes revisar una matrícula demostrativa desde la sección "
            "**Matrícula simulada**. En un proceso real debes verificar el calendario, "
            "los cursos habilitados, los requisitos y los pagos en los canales oficiales de UTP."
        )
    if any(p in texto for p in ["carrera", "carreras", "especialidad"]):
        return (
            "🎓 **CARRERAS**\n\n"
            "Ingresa a la sección **Carreras** para explorar el catálogo ilustrativo, "
            "leer una breve descripción y conocer cursos de ejemplo por ciclo."
        )
    if any(p in texto for p in ["curso", "cursos", "asignatura"]):
        return (
            "📘 **CURSOS**\n\n"
            "En la sección **Cursos** selecciona una carrera y un ciclo. "
            "El sistema mostrará asignaturas de ejemplo para fines de demostración."
        )
    if any(p in texto for p in ["horario", "horarios", "turno", "turnos", "clases"]):
        return (
            "🕒 **TURNOS Y HORARIOS**\n\n"
            "Puedes consultar los turnos mañana, tarde y noche en la sección "
            "**Turnos y horarios**. Los bloques mostrados son referenciales."
        )
    if any(p in texto for p in ["nota", "notas", "calificación", "calificacion"]):
        return (
            "📝 **CONSULTA DE NOTAS**\n\n"
            "Las calificaciones reales se consultan en el portal institucional. "
            "Este prototipo no accede a notas ni a datos personales de estudiantes."
        )
    if any(p in texto for p in ["traslado", "cambio de carrera", "convalidación", "convalidacion"]):
        return (
            "🔄 **TRASLADOS Y CONVALIDACIONES**\n\n"
            "Los requisitos dependen de la evaluación académica y del procedimiento vigente. "
            "Solicita orientación por los canales oficiales de UTP antes de iniciar el trámite."
        )
    if any(p in texto for p in ["pago", "pagos", "pensión", "pension", "deuda"]):
        return (
            "💳 **PAGOS Y PENSIONES**\n\n"
            "Revisa conceptos, fechas y medios de pago en los canales oficiales de UTP. "
            "Este prototipo no consulta saldos ni realiza transacciones."
        )
    if any(p in texto for p in ["constancia", "certificado", "documento"]):
        return (
            "📄 **CONSTANCIAS Y DOCUMENTOS**\n\n"
            "Consulta los requisitos, costos y plazos vigentes en la plataforma y los "
            "canales oficiales de atención al estudiante."
        )
    if any(p in texto for p in ["contacto", "ayuda", "asesor", "atención", "atencion"]):
        return (
            "☎️ **ATENCIÓN AL ESTUDIANTE**\n\n"
            "Para casos personales o trámites reales, utiliza los canales oficiales de UTP. "
            "SAE 2.0 es un prototipo académico demostrativo."
        )
    return (
        "🤔 No encontré una respuesta específica. Puedes preguntarme por **carreras, cursos, "
        "matrícula, turnos, horarios, notas, traslados o pagos**."
    )

# ------------------------- ESTILO VISUAL -------------------------
st.markdown("""
<style>
:root { --red:#E31B36; --red2:#FF5268; --panel:#171923; }
.stApp {
    background: radial-gradient(ellipse at 80% 0%, rgba(174,15,39,.18), transparent 35%),
                linear-gradient(135deg,#08090E 0%,#10121A 55%,#090A10 100%);
    color:#F7F7FA;
}
[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#10121A,#090A10);
    border-right:1px solid rgba(227,27,54,.4);
}
[data-testid="stSidebar"] * { color:#F7F7FA !important; }
h1,h2,h3 { color:white !important; }
.block-container { max-width:1450px; padding-top:1.8rem; }
.stButton>button {
    min-height:44px; width:100%; color:white !important;
    background:linear-gradient(135deg,#29202A,#171923) !important;
    border:1px solid rgba(255,82,104,.55) !important;
    border-radius:12px !important; font-weight:700 !important;
    transition:all .2s ease;
}
.stButton>button:hover {
    background:linear-gradient(135deg,#8D1028,#4A101F) !important;
    border-color:#FF5268 !important; transform:translateY(-2px);
    box-shadow:0 0 18px rgba(227,27,54,.3);
}
[data-testid="stTextInput"] input, [data-testid="stChatInput"] textarea {
    color:white !important; background:#191C27 !important;
    border:1px solid rgba(255,82,104,.5) !important;
}
.sae-hero {
    padding:24px; border:1px solid rgba(255,82,104,.5); border-radius:20px;
    background:linear-gradient(115deg,rgba(30,15,25,.98),rgba(12,14,21,.98));
    box-shadow:0 0 25px rgba(227,27,54,.12); margin-bottom:22px;
}
.sae-kicker { color:#FF7182; font-weight:800; letter-spacing:.12em; }
.sae-card {
    background:linear-gradient(145deg,#20222E,#141620);
    border:1px solid rgba(255,82,104,.28); border-radius:16px;
    padding:18px; min-height:130px; margin-bottom:10px;
}
.sae-card h3 { margin-top:0; }
div[data-testid="stMetric"] {
    background:#191C27; border:1px solid rgba(255,82,104,.3);
    padding:12px; border-radius:14px;
}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# ------------------------- ENCABEZADO -------------------------
def mostrar_encabezado():
    col1, col2 = st.columns([1, 3])
    with col1:
        try:
            st.image("SAE_logo_transparente.png", use_container_width=True)
        except Exception:
            st.markdown("<div class='sae-card'><h2>🎓 SAE 2.0</h2></div>", unsafe_allow_html=True)
    with col2:
        
        st.markdown("""
        <style>
        .sae-hero {
            position: relative;
            overflow: hidden;
            isolation: isolate;
        }

        .sae-hero::before {
            content: "";
            position: absolute;
            inset: 0;
            padding: 2px;
            border-radius: inherit;
            background: conic-gradient(
                from 0deg,
                transparent 0deg 325deg,
                rgba(255, 23, 68, 0.08) 333deg,
                rgba(255, 23, 68, 0.35) 342deg,
                #ff1744 350deg,
                rgba(255, 23, 68, 0.75) 355deg,
                transparent 360deg
            );
            -webkit-mask:
                linear-gradient(#fff 0 0) content-box,
                linear-gradient(#fff 0 0);
            -webkit-mask-composite: xor;
            mask-composite: exclude;
            animation: sae-luz 8s linear infinite;
            pointer-events: none;
            z-index: 2;
        }

        .sae-hero > * {
            position: relative;
            z-index: 1;
        }

        @keyframes sae-luz {
            to {
                transform: rotate(360deg);
            }
        }
        </style>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="sae-hero">
          <div class="sae-kicker">SISTEMA DE ATENCIÓN AL ESTUDIANTE</div>
          <h1 style="font-size:2.7rem;margin:.25rem 0;">SAE 2.0</h1>
          <p style="font-size:1.08rem;margin:0;">Tu espacio de orientación académica · Prototipo interactivo</p>
        </div>
        """, unsafe_allow_html=True)

# ------------------------- MENÚ -------------------------
if __import__("os").path.exists("SAE_logo_transparente.png"):
  if os.path.exists("SAE_logo_transparente.png"):
    st.sidebar.image("SAE_logo_transparente.png", width=205)
else:
    st.sidebar.title("🎓 SAE 2.0")
st.sidebar.title("SAE 2.0")
st.sidebar.caption("Sistema de información estudiantil")

menu = [
    "🏠 Inicio",
    "💬 Asistente virtual",
    "🎓 Carreras",
    "📘 Cursos",
    "🕒 Turnos y horarios",
    "📝 Matrícula simulada",
    "📋 Registro de consultas",
    "ℹ️ Acerca del proyecto"
]
seccion = st.sidebar.radio("MENÚ PRINCIPAL", menu, key="menu_sae")

def volver_inicio():
    st.session_state["menu_sae"] = "🏠 Inicio"

st.markdown("""
<style>

.st-key-btn_inicio_flotante {
    position: fixed;
    top: 125px;
    right: 28px;
    left: auto;
    z-index: 999999;
}

.st-key-btn_inicio_flotante button {
    background: linear-gradient(90deg, #8b001b, #ed174c);
    color: white;
    border: 1px solid #ff5277;
    border-radius: 14px;
    font-weight: 900;
    box-shadow: 0 0 12px #ed174c, 0 0 25px #ed174c66;
    transition: all 0.3s ease;
}

.st-key-btn_inicio_flotante button:hover {
    background: linear-gradient(90deg, #ed174c, #ff315f);
    box-shadow: 0 0 20px #ff315f, 0 0 35px #ed174c;
    transform: scale(1.08);
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.button(
    "🏠 INICIO",
    key="btn_inicio_flotante",
    on_click=volver_inicio
)


st.markdown("""
<style>
section[data-testid="stSidebar"] .stButton > button {
    background: linear-gradient(90deg, #8b001b, #ed174c);
    color: white;
    border: 1px solid #ff5277;
    border-radius: 12px;
    font-weight: 800;
    box-shadow: 0 0 10px #ed174c, 0 0 22px rgba(237,23,76,0.35);
    transition: all 0.3s ease;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    background: linear-gradient(90deg, #ed174c, #ff315f);
    box-shadow: 0 0 18px #ff315f, 0 0 32px #ed174c;
    transform: scale(1.03);
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.button(
    "⌂  VOLVER AL MENÚ PRINCIPAL",
    use_container_width=True,
    on_click=lambda: st.session_state.update({"menu_sae": "🏠 Inicio"})
)

st.sidebar.divider()
st.sidebar.info("Prototipo académico demostrativo · TIC'S")
st.sidebar.caption("Los catálogos y horarios son datos simulados.")

# ------------------------- INICIO -------------------------
if seccion == "🏠 Inicio":
    mostrar_encabezado()
    st.subheader("¡Bienvenido! 👋")
    st.write("Explora los módulos del SAE 2.0 y realiza una consulta de prueba.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Módulos", "8", "Interacción académica")
    c2.metric("Turnos", "3", "Mañana · Tarde · Noche")
    c3.metric("Carreras demo", str(len(CATALOGO)), "Catálogo ilustrativo")
    st.markdown("### ¿Qué deseas consultar?")
    accesos = st.columns(4)
    accesos_data = [
        ("🎓 Carreras", "🎓 Carreras"),
        ("📘 Cursos", "📘 Cursos"),
        ("🕒 Horarios", "🕒 Turnos y horarios"),
        ("💬 Hacer una consulta", "💬 Asistente virtual")
    ]
   
    for col, (etiqueta, destino) in zip(accesos, accesos_data):
        with col:
            st.button(
                etiqueta,
                use_container_width=True,
                on_click=lambda d=destino: st.session_state.update({"menu_sae": d})
            )
            
    st.markdown("""
    <div class="sae-card">
      <h3>🚀 ¿Qué puedes hacer en SAE 2.0?</h3>
      Consultar carreras y cursos de ejemplo, revisar turnos y horarios referenciales,
      simular una selección de matrícula y conversar con el asistente virtual.
    </div>
    """, unsafe_allow_html=True)

# ------------------------- ASISTENTE -------------------------
elif seccion == "💬 Asistente virtual":
    mostrar_encabezado()
    st.subheader("💬 Asistente virtual")
    st.write("Hola, soy SAE 2.0. Escribe tu consulta o selecciona un tema.")
    preguntas_rapidas = [
        "¿Qué carreras puedo consultar?",
        "¿Cómo reviso los cursos por ciclo?",
        "¿Qué turnos están disponibles?",
        "¿Cómo simulo mi matrícula?",
        "¿Dónde consulto mis notas?"
    ]
    cols = st.columns(5)
    for col, q in zip(cols, preguntas_rapidas):
        with col:
            if st.button(q, key="rapida_"+q, use_container_width=True):
                r = responder(q)
                guardar_consulta(q, r)
                st.session_state["pregunta_actual"] = q
                st.session_state["respuesta_actual"] = r
    pregunta = st.chat_input("Escribe aquí tu consulta...")
    if pregunta:
        respuesta = responder(pregunta)
        guardar_consulta(pregunta, respuesta)
        st.session_state["pregunta_actual"] = pregunta
        st.session_state["respuesta_actual"] = respuesta
    if "respuesta_actual" in st.session_state:
        st.markdown("### 👤 Tu consulta")
        st.info(st.session_state["pregunta_actual"])
        st.markdown("### 🤖 SAE 2.0 responde")
        st.markdown(st.session_state["respuesta_actual"])
    else:
        st.caption("Ejemplo: ¿Qué cursos tiene Ingeniería de Sistemas en el segundo ciclo?")

# ------------------------- CARRERAS -------------------------
elif seccion == "🎓 Carreras":
    mostrar_encabezado()
    st.subheader("🎓 Catálogo demostrativo de carreras")
    carrera = st.selectbox("Selecciona una carrera", list(CATALOGO.keys()))
    info = CATALOGO[carrera]
    st.markdown(f"<div class='sae-card'><h3>{carrera}</h3>{info['descripcion']}</div>", unsafe_allow_html=True)
    ciclo = st.selectbox("Consulta cursos de un ciclo", sorted(info["cursos"].keys()), format_func=lambda x: f"{x}.° ciclo")
    st.markdown("#### Cursos de ejemplo")
    for curso in info["cursos"][ciclo]:
        st.write("📘 " + curso)
    st.caption("Catálogo y cursos ilustrativos para la presentación; verificar la malla curricular oficial.")

# ------------------------- CURSOS -------------------------
elif seccion == "📘 Cursos":
    mostrar_encabezado()
    st.subheader("📘 Consulta de cursos")
    carrera = st.selectbox("Carrera", list(CATALOGO.keys()), key="carrera_cursos")
    ciclo = st.selectbox("Ciclo académico", sorted(CATALOGO[carrera]["cursos"].keys()),
                         format_func=lambda x: f"{x}.° ciclo", key="ciclo_cursos")
    cursos = CATALOGO[carrera]["cursos"][ciclo]
    st.success(f"Se encontraron {len(cursos)} cursos de ejemplo.")
    for i, curso in enumerate(cursos, 1):
        st.markdown(f"<div class='sae-card'><b>Curso {i}</b><br>{curso}</div>", unsafe_allow_html=True)

# ------------------------- TURNOS Y HORARIOS -------------------------
elif seccion == "🕒 Turnos y horarios":
    mostrar_encabezado()
    st.subheader("🕒 Turnos y horarios referenciales")
    turno = st.radio("Selecciona un turno", list(TURNOS.keys()), horizontal=True)
    st.markdown(f"### Turno {turno}")
    horario_data = []
    for i, (rango, bloque) in enumerate(TURNOS[turno]):
        horario_data.append({"Bloque": bloque, "Hora": rango, "Día sugerido": DIAS[i]})
    st.dataframe(horario_data, use_container_width=True, hide_index=True)
    st.info("Estos bloques son simulados. Los horarios reales dependen de la programación y matrícula institucional.")

# ------------------------- MATRÍCULA SIMULADA -------------------------
elif seccion == "📝 Matrícula simulada":
    mostrar_encabezado()
    st.subheader("📝 Simulador de matrícula")
    st.write("Completa los campos para generar un registro de demostración. No realiza una matrícula real.")
    with st.form("form_matricula"):
        estudiante = st.text_input("Nombre del estudiante (puedes usar un nombre ficticio)")
        carrera = st.selectbox("Carrera", list(CATALOGO.keys()))
        ciclo = st.selectbox("Ciclo", [1, 2, 3, 4], format_func=lambda x: f"{x}.° ciclo")
        turno = st.selectbox("Turno preferido", list(TURNOS.keys()))
        cursos_disponibles = CATALOGO[carrera]["cursos"][ciclo]
        cursos = st.multiselect("Selecciona cursos", cursos_disponibles, default=cursos_disponibles[:2])
        confirmar = st.form_submit_button("✅ Generar matrícula simulada")
    if confirmar:
        if not estudiante.strip():
            st.error("Escribe un nombre para generar el registro.")
        elif not cursos:
            st.error("Selecciona al menos un curso.")
        else:
            guardar_matricula(estudiante.strip(), carrera, ciclo, turno, cursos)
            st.success("¡Registro de matrícula demostrativa generado!")
            st.write({
                "Estudiante": estudiante,
                "Carrera": carrera,
                "Ciclo": f"{ciclo}.°",
                "Turno": turno,
                "Cursos": cursos
            })
            st.warning("Este comprobante es solo una simulación académica; no tiene validez administrativa.")
    with st.expander("Ver registros de matrículas simuladas"):
        registros = obtener_matriculas()
        if registros:
            st.dataframe(
                [{"Estudiante": x[0], "Carrera": x[1], "Ciclo": x[2], "Turno": x[3],
                  "Cursos": x[4], "Fecha": x[5]} for x in registros],
                use_container_width=True, hide_index=True
            )
        else:
            st.info("Todavía no hay matrículas simuladas.")

# ------------------------- REGISTRO DE CONSULTAS -------------------------
elif seccion == "📋 Registro de consultas":
    mostrar_encabezado()
    st.subheader("📋 Historial de consultas")
    datos = obtener_consultas()
    if datos:
        st.dataframe(
            [{"Pregunta": x[0], "Respuesta": x[1], "Fecha": x[2]} for x in datos],
            use_container_width=True, hide_index=True
        )
        st.metric("Consultas registradas", len(datos))
    else:
        st.info("Todavía no se han registrado consultas. Prueba el asistente virtual.")

# ------------------------- ACERCA DEL PROYECTO -------------------------
elif seccion == "ℹ️ Acerca del proyecto":
    mostrar_encabezado()
    st.subheader("Acerca de SAE 2.0")
    st.write("""
    **SAE 2.0** es un prototipo académico de asistente virtual orientado a facilitar
    la consulta de información estudiantil desde una sola interfaz.
    """)
    st.markdown("### Tecnologías utilizadas")
    st.write("- **Python:** lógica y procesamiento de consultas.")
    st.write("- **Streamlit:** interfaz web interactiva.")
    st.write("- **SQLite:** almacenamiento local del historial y registros de prueba.")
    st.write("- **HTML y CSS:** personalización visual.")
    st.markdown("### Funcionalidades implementadas")
    st.write("- Orientación automatizada por palabras clave.")
    st.write("- Catálogo demostrativo de carreras y cursos.")
    st.write("- Consulta de turnos y horarios referenciales.")
    st.write("- Simulación de selección de cursos y matrícula.")
    st.write("- Registro de consultas y matrículas simuladas.")
    st.warning(
        "Alcance y limitaciones: es un prototipo demostrativo. No está conectado a los "
        "sistemas internos de UTP, no valida identidad, no consulta notas reales y no "
        "realiza matrículas, pagos ni trámites oficiales."
    )

st.markdown(
    "<div style='text-align:center;color:#9FA2AE;padding:22px 5px 5px;'>"
    "SAE 2.0 · Prototipo académico demostrativo · TIC'S</div>",
    unsafe_allow_html=True
)
