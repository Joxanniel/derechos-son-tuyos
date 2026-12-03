"""Derechos son tuyos — recorrido educativo interactivo (Entrega 5).

Fuentes: transcripciones compartidas para los siete videos por la persona
estudiante y materiales originales de Espacios Abiertos / CPI.
Este prototipo no está afiliado a las organizaciones y no recopila datos
personales. No constituye asesoramiento legal.
"""

from base64 import b64encode
from html import escape
from pathlib import Path
from urllib.parse import quote, urlsplit, urlunsplit
import streamlit as st

st.set_page_config(
    page_title="Derechos son tuyos · Mi comunidad",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE = Path(__file__).resolve().parent
FUENTE = "https://espaciosabiertos.org/derecho-a-tener-derechos-2/"
EA = "https://espaciosabiertos.org/"
CPI = "https://periodismoinvestigativo.com/"

# Los siete temas y enlaces corresponden a la serie original (orden oficial).
# Los casos y las preguntas son propuestas didácticas originales basadas en
# las transcripciones aportadas y en las explicaciones del proyecto oficial.
TEMAS = [
    {
        "id": "derechos",
        "nombre": "Derecho a tener derechos",
        "breve": "Tener derechos",
        "lugar": "Plaza de la comunidad",
        "icono": "🌍",
        "color": "#e8f2fd",
        "resumen": (
            "Todas las personas tienen derechos por el hecho de ser humanas. "
            "No son regalos: muchas protecciones se han conquistado mediante "
            "luchas sociales y deben reconocerse sin exclusión."
        ),
        "ideas": [
            "Los derechos no se compran ni dependen de completar una solicitud.",
            "La historia de los derechos incluye luchas contra la exclusión.",
            "Conocer los derechos permite defenderlos y respetar los ajenos.",
        ],
        "caso": (
            "Un grupo dice que las personas recién llegadas a la comunidad "
            "no merecen ningún derecho porque no nacieron allí."
        ),
        "pregunta": "¿Qué idea del video ayuda a cuestionar esa afirmación?",
        "opciones": [
            "Los derechos dependen de cuánto dinero tenga la persona.",
            "Todas las personas merecen respeto y derechos por ser humanas.",
            "Solamente tienen derechos quienes reciben un permiso especial.",
        ],
        "correcta": 1,
        "feedback": (
            "El video insiste en que los derechos pertenecen a las personas, "
            "aunque existan situaciones en las que sean vulnerados."
        ),
        "reflexion": "¿Qué acciones ayudarían a evitar la exclusión en tu escuela o comunidad?",
        "video": "https://youtu.be/rMizWVmnEZA",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Derecho-FINAL.pdf",
        "nota_video": "El video explica por qué los derechos no son regalos y recuerda las luchas para reconocerlos.",
    },
    {
        "id": "educacion",
        "nombre": "Derecho a la educación",
        "breve": "Educación",
        "lugar": "Escuela",
        "icono": "🏫",
        "color": "#e4f1fb",
        "resumen": (
            "La educación debe contribuir al desarrollo pleno de cada persona. "
            "Además de aprender materias, importa contar con un entorno "
            "seguro, inclusivo, creativo y respetuoso de las diferencias."
        ),
        "ideas": [
            "La escuela debe estimular la curiosidad y el pensamiento crítico.",
            "La enseñanza debe promover respeto y convivencia.",
            "El acceso real necesita condiciones y recursos adecuados.",
        ],
        "caso": (
            "Una alumna no puede participar en actividades escolares porque "
            "la escuela no ha preparado acomodos ni herramientas accesibles."
        ),
        "pregunta": "¿Qué respuesta favorece mejor el derecho a la educación?",
        "opciones": [
            "Excluirla de las actividades hasta el próximo año.",
            "Ofrecerle apoyos y condiciones para que pueda participar.",
            "Decir que el acceso a la escuela es suficiente, sin importar la calidad.",
        ],
        "correcta": 1,
        "feedback": (
            "El video destaca que la educación necesita herramientas, "
            "libertad y condiciones para el desarrollo pleno de cada estudiante."
        ),
        "reflexion": "¿Qué cambiarías de una escuela para que todas las personas puedan aprender?",
        "video": "https://youtu.be/fMN7G4piQV0",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Educacion-FINAL.pdf",
        "nota_video": "El video invita a pensar si las escuelas ofrecen las condiciones necesarias para aprender.",
    },
    {
        "id": "informacion",
        "nombre": "Derecho de acceso a la información",
        "breve": "Información",
        "lugar": "Oficina de información pública",
        "icono": "📰",
        "color": "#ececfb",
        "resumen": (
            "Tener acceso a información pública permite entender decisiones "
            "del Estado, hacer preguntas y participar informadamente. "
            "La falta de transparencia puede afectar a comunidades enteras."
        ),
        "ideas": [
            "La información es necesaria para tomar decisiones bien fundamentadas.",
            "Las autoridades deben rendir cuentas sobre asuntos públicos.",
            "Preguntar y verificar fuentes fortalece la participación ciudadana.",
        ],
        "caso": (
            "Una comunidad quiere conocer un proyecto público, pero la oficina "
            "responsable responde con evasivas y no entrega los documentos."
        ),
        "pregunta": "¿Qué herramienta necesita la comunidad para evaluar el proyecto?",
        "opciones": [
            "Rumores sin verificar.",
            "Acceso a documentos y datos públicos pertinentes.",
            "Aceptar la decisión sin hacer preguntas.",
        ],
        "correcta": 1,
        "feedback": (
            "La dramatización del video critica las respuestas evasivas y "
            "resalta la importancia de la transparencia del Estado."
        ),
        "reflexion": "¿Qué información solicitarías para comprender mejor una decisión pública?",
        "video": "https://youtu.be/1ZD-S44Y36E",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Informacion-FINAL.pdf",
        "nota_video": "El video utiliza humor y una rueda de prensa ficticia para mostrar las consecuencias de la opacidad.",
    },
    {
        "id": "participacion",
        "nombre": "Derecho a la participación política",
        "breve": "Participación",
        "lugar": "Centro comunitario",
        "icono": "🗣️",
        "color": "#f9eddf",
        "resumen": (
            "Participar políticamente no se limita a votar. También supone "
            "organizarse, debatir, presentar propuestas y procurar que las "
            "decisiones públicas consideren las voces de la comunidad."
        ),
        "ideas": [
            "La organización vecinal puede hacer visibles necesidades colectivas.",
            "Escuchar distintas voces no equivale todavía a considerar sus propuestas.",
            "La participación puede ocurrir dentro y fuera de las elecciones.",
        ],
        "caso": (
            "En un barrio se convoca una reunión comunitaria para conversar "
            "sobre un problema que afecta a sus residentes."
        ),
        "pregunta": "¿Cuál acción representa una participación política significativa?",
        "opciones": [
            "Organizarse, escuchar a la comunidad y elaborar propuestas.",
            "Dejar que una sola persona decida por todas.",
            "Asistir sin permitir que nadie exprese sus necesidades.",
        ],
        "correcta": 0,
        "feedback": (
            "El video presenta una reunión de vecinos; el material oficial "
            "explica que participar significa también proponer soluciones colectivas."
        ),
        "reflexion": "¿Cómo conseguirías que más voces participen en una decisión del barrio?",
        "video": "https://youtu.be/KL3BpPgW2FY",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Opinion-Politica-FINAL.pdf",
        "nota_video": "El video muestra cómo una comunidad convoca una reunión y se organiza para defender sus derechos.",
    },
    {
        "id": "justicia",
        "nombre": "Derecho de acceso a la justicia",
        "breve": "Justicia",
        "lugar": "Tribunal",
        "icono": "⚖️",
        "color": "#e4f2ea",
        "resumen": (
            "Acceder a la justicia implica poder recurrir a mecanismos legales "
            "para proteger derechos de manera efectiva e igualitaria, sin que "
            "el dinero, el prejuicio u otras barreras decidan el trato recibido."
        ),
        "ideas": [
            "El trato justo no debe depender de prejuicios sobre la persona.",
            "Los costos y demoras pueden dificultar el acceso efectivo.",
            "Defender un derecho también protege el principio de igualdad.",
        ],
        "caso": (
            "Una persona llega a un proceso judicial sin abogado, enfrenta "
            "una demora extensa y siente que la juzgan por su apariencia."
        ),
        "pregunta": "¿Qué condición favorece el acceso a la justicia?",
        "opciones": [
            "Que el trato dependa de la apariencia de la persona.",
            "Que solamente pueda defenderse quien tiene mucho dinero.",
            "Que existan mecanismos de atención justos y sin discriminación.",
        ],
        "correcta": 2,
        "feedback": (
            "La escena judicial del video señala barreras económicas, "
            "prejuicios y retrasos que pueden impedir una defensa adecuada."
        ),
        "reflexion": "¿Qué obstáculos pueden hacer que una persona desista de reclamar justicia?",
        "video": "https://youtu.be/YurWptHGE5M",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Acceso-Justicia-FINAL.pdf",
        "nota_video": "El video representa un proceso judicial con demoras, costos y posibles prejuicios.",
    },
    {
        "id": "trabajo",
        "nombre": "Derecho al trabajo",
        "breve": "Trabajo",
        "lugar": "Lugar de empleo",
        "icono": "🧰",
        "color": "#f6e9e8",
        "resumen": (
            "Todas las personas deben poder buscar y escoger trabajo sin "
            "discriminación. El proyecto también destaca la importancia "
            "de condiciones laborales seguras y una remuneración justa."
        ),
        "ideas": [
            "El género no debe impedir acceder a un empleo.",
            "El derecho al trabajo exige un trato digno.",
            "Las oportunidades deben basarse en condiciones justas y no estereotipos.",
        ],
        "caso": (
            "Una joven que acaba de graduarse solicita el trabajo que ha "
            "soñado, pero alguien le dice que no puede desempeñarlo por ser mujer."
        ),
        "pregunta": "¿Qué problema presenta principalmente esta situación?",
        "opciones": [
            "Una decisión justificada por el género de la aspirante.",
            "Un trato discriminatorio que limita sus oportunidades laborales.",
            "Una prueba de que todas las personas tienen las mismas oportunidades.",
        ],
        "correcta": 1,
        "feedback": (
            "En el relato de María, el género aparece como barrera para "
            "alcanzar su proyecto laboral. El derecho al trabajo cuestiona esa exclusión."
        ),
        "reflexion": "¿Qué debería evaluar un patrono al seleccionar a una persona para un empleo?",
        "video": "https://youtu.be/p4gJn6G36VM",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Trabajo-FINAL.pdf",
        "nota_video": "La historia de María se centra en obstáculos para cumplir su aspiración laboral.",
    },
    {
        "id": "dignidad",
        "nombre": "Derecho a la dignidad humana",
        "breve": "Dignidad",
        "lugar": "Hogar y comunidad",
        "icono": "🏠",
        "color": "#f4eafb",
        "resumen": (
            "Cada persona tiene valor por el hecho de existir. Vivir con dignidad "
            "se relaciona con el respeto, la libertad, la no discriminación "
            "y necesidades como vivienda segura, salud y alimentación."
        ),
        "ideas": [
            "La dignidad pertenece a todas las personas, sin exclusiones.",
            "Una casa segura y alimentación adecuada son condiciones importantes.",
            "La solidaridad y la participación ayudan a defender la dignidad.",
        ],
        "caso": (
            "Una familia no cuenta con vivienda segura y recibe un trato "
            "discriminatorio al solicitar ayuda en su comunidad."
        ),
        "pregunta": "¿Qué respuesta se acerca más al respeto a la dignidad humana?",
        "opciones": [
            "Negar ayuda por el origen social de la familia.",
            "Considerar la seguridad, el respeto y las necesidades de esa familia.",
            "Afirmar que la dignidad depende de la posición económica.",
        ],
        "correcta": 1,
        "feedback": (
            "El video vincula la dignidad con la vida libre de discriminación "
            "y con condiciones materiales para vivir adecuadamente."
        ),
        "reflexion": "¿Qué tres cosas necesita una persona para vivir con dignidad?",
        "video": "https://youtu.be/yTGCsf9OpmA",
        "pdf": "https://espaciosabiertos.org/wp-content/uploads/Dignidad-FINAL.pdf",
        "nota_video": "El video relaciona la dignidad con vivienda segura, alimentación, educación, trabajo digno y una vida libre de violencia.",
    },
]

IDS = [t["id"] for t in TEMAS]
PISTAS = [
    "Piensa en qué tienen en común todas las personas, aunque hayan nacido en lugares diferentes.",
    "Busca una opción que cambie las condiciones que impiden participar en la escuela.",
    "Piensa qué información oficial ayudaría a conocer cómo tomó la decisión el municipio.",
    "Identifica la opción que permite que el vecindario se organice y tome parte en la decisión.",
    "Fíjate en las barreras que dificultan entender el proceso o conseguir orientación.",
    "Distingue entre las capacidades para el puesto y un estereotipo sobre quién puede ocuparlo.",
    "Considera tanto las necesidades básicas de la familia como el trato que recibe.",
]
for tema, pista in zip(TEMAS, PISTAS):
    tema["pista"] = pista

POR_ID = {t["id"]: t for t in TEMAS}
TOTAL = len(TEMAS)
MAPA = [
    ("Plaza", 18, 23, "Derechos"),
    ("Escuela", 50, 23, "Educacion"),
    ("Oficina pública", 78, 23, "Informacion"),
    ("Centro comunal", 18, 55.5, "PartPolitica"),
    ("Tribunal", 50, 55.5, "Justicia"),
    ("Empleo", 78, 55.5, "Trabajo"),
    ("Hogares", 48, 89, "Dignidad"),
]

# ---------------------------------------------------------------
# Estado de sesión: nada se guarda en servidores ni bases de datos.
# ---------------------------------------------------------------
if "completados" not in st.session_state:
    st.session_state.completados = []
if "respuestas" not in st.session_state:
    st.session_state.respuestas = {}
if "reflexiones" not in st.session_state:
    st.session_state.reflexiones = {}


def navegar(vista: str, tema_id: str | None = None) -> None:
    """Actualizar la URL y cambiar de pantalla desde cualquier botón."""
    params = {"vista": vista}
    if tema_id:
        params["tema"] = tema_id
    st.query_params.from_dict(params)


def progreso() -> None:
    cantidad = len(set(st.session_state.completados))
    st.html(f'<div class="avance"><strong>Preguntas completadas</strong><b>{cantidad} de {TOTAL}</b></div>'
            f'<progress class="avance-barra" aria-label="Preguntas completadas" value="{cantidad}" max="{TOTAL}"></progress>')


def imagen(nombre: str, alt: str, clase: str) -> None:
    archivo = BASE / "images" / nombre
    tipos = {".jpg": "jpeg", ".png": "png", ".webp": "webp"}
    datos = b64encode(archivo.read_bytes()).decode("ascii")
    st.html(f'<img class="{clase}" src="data:image/{tipos[archivo.suffix]};base64,{datos}" '
            f'alt="{escape(alt)}">')


def pie() -> None:
    st.divider()
    st.caption("Adaptación académica de la serie de Espacios Abiertos y el Centro de Periodismo Investigativo.")
    izquierda, derecha = st.columns(2)
    with izquierda:
        st.button("Acerca del proyecto", key="pie_acerca", on_click=navegar, args=("acerca",))
    with derecha:
        st.link_button("Serie y materiales originales ↗", FUENTE)


estilos_mapa = "".join(
    f".st-key-parada_{t['id']} {{left:{x}%;top:{y}%;}}"
    for t, (_, x, y, _) in zip(TEMAS, MAPA)
)
st.html("""
<style>
  .block-container {max-width:950px; padding-top:3.4rem; padding-bottom:3rem;}
  .escena-barrio {display:grid;grid-template-columns:minmax(180px,42%) 1fr;align-items:center;background:#f4f0df;color:#173e38;border:2px solid #426658;border-radius:16px;overflow:hidden;}
  .escena-barrio img {width:100%;display:block;}
  .escena-barrio div {padding:1rem 1.25rem;}
  .escena-barrio small {font-weight:700;color:#36594f;}
  .escena-barrio h3 {margin:.35rem 0;padding:0;}
  .escena-barrio p {margin:0;line-height:1.5;}
  @media(max-width:600px){.escena-barrio{grid-template-columns:1fr;}.escena-barrio img{max-height:190px;object-fit:contain;background:#e9ead8;}}
  .escena-barrio {background:#fffaf0;border:1px solid #9fae91;box-shadow:0 4px 0 #e2e4d4;}
  .escena-barrio small {display:inline-block;padding:.23rem .65rem;border-radius:1rem;background:#dce9d7;color:#274d41;}
  .escena-barrio.revisar small {background:#ffe0a5;color:#613e18;}
  .escena-barrio.resuelta small {background:#bde7cf;color:#194c39;}
  .escena-barrio h3 {font-size:1.6rem;letter-spacing:-.025em;}
  [data-testid="stRadio"] [role="radiogroup"] {gap:.5rem;}
  [data-testid="stRadio"] [role="radiogroup"] label {padding:.65rem .85rem;border:1px solid #c6cbbd;border-radius:.8rem;background:#fffdf7;min-height:44px;}
  [data-testid="stRadio"] label:has(input:checked) {border-color:#316653;background:#e7f2e6;box-shadow:inset 3px 0 #316653;}
  [data-testid="stRadio"] label:focus-within {outline:2px solid #316653;outline-offset:2px;}
  [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    background-color:#fffbf2;
    background-image:radial-gradient(ellipse at 2% 5%,#ccebe2 0,transparent 43%),
      radial-gradient(ellipse at 99% 38%,#ffe5be 0,transparent 44%),
      linear-gradient(160deg,#fff9ea 25%,#fffbf4 60%,#edf6ef);
    background-attachment:fixed;
  }
  .block-container {background:#fffdf7;border-radius:0 0 26px 26px;
    box-shadow:0 12px 48px #25493f12;border-inline:1px solid #d9dfcd;}
  .avance {display:flex;justify-content:space-between;align-items:center;color:#213c36;font-size:.98rem;}
  .avance b {color:#55266d;}
  .avance-barra {appearance:none;display:block;width:100%;height:14px;border:1px solid #718078;border-radius:12px;overflow:hidden;background:#e2e7df;margin:.35rem 0 .6rem;}
  .avance-barra::-webkit-progress-bar {background:#e2e7df;}
  .avance-barra::-webkit-progress-value {background:#703898;}
  .avance-barra::-moz-progress-bar {background:#703898;}
  [data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] p,
  [data-testid="stHeader"] button {color:#34483f!important;}
  .block-container h1 {color:#174c44;letter-spacing:-.035em;line-height:1.12;}
  .block-container h2 {color:#28534d;}
  [data-testid="stProgress"] [role="progressbar"] > div {background-color:#26786c;}
  .block-container .stButton button[kind="primary"] {background:#21675f;color:white;
    border:1px solid #18564f;border-radius:12px;box-shadow:0 3px 0 #123e37;}
  .block-container .stButton button[kind="primary"]:hover {background:#174f48;}
  .serie {box-shadow:0 5px 0 #eeb79a;}
  @media(max-width:600px){.block-container {border:0;}}
  .st-key-mapa_interactivo button::after,.sello-logro {display:inline-grid;place-items:center;background:#703898;color:white;border:2px solid white;border-radius:50%;font:900 23px/1 sans-serif;width:32px;height:32px;box-shadow:0 1px 3px #39214355;}
  .st-key-mapa_interactivo button::after {position:absolute;right:-6px;top:-19px;pointer-events:none;}
  .logro-barrio {display:flex;align-items:center;gap:.8rem;padding:.9rem 1rem;border-radius:14px;border:2px solid #8756a3;background:#f4eafa;color:#45235d;font-weight:700;}
  .logro-barrio .sello-logro {flex:none;width:42px;height:42px;font-size:30px;}
  .serie, .ilustracion {display:block;width:100%;height:auto;border-radius:16px;}
  .serie {margin-bottom:.4rem;}
  .intro {font-size:1.12rem;max-width:43rem;line-height:1.65;}
  .tarjeta, .caso {color:#172e2c;border-radius:10px;padding:1.15rem;line-height:1.65;}
  .caso {background:#f1eee6;border-left:5px solid #c65b4c;}
  .marca {width:auto;height:auto;max-width:min(100%,230px);max-height:108px;object-fit:contain;}
  .st-key-mapa_interactivo {position:relative;}
  .st-key-mapa_interactivo [class*="st-key-parada_"] {
    position:absolute;width:max-content;max-width:31%;transform:translate(-50%,-50%);z-index:1;
  }
  .st-key-mapa_interactivo button {
    background:#fffdf6;color:#154943;border:2px solid #235854;
    border-radius:12px;min-height:44px;padding:.25rem .52rem;
    box-shadow:0 3px 0 #235854;line-height:1.1;
  }
  .st-key-mapa_interactivo button p {font-size:clamp(.76rem,2.2vw,.97rem);line-height:1.15;}
  .st-key-mapa_interactivo button:hover {color:#fff;background:#235854;transform:translateY(-2px);}
  .st-key-mapa_interactivo button {transition:transform .16s ease,background-color .16s ease;}
  .st-key-panel_tema {animation:entrada .23s ease-out;}
  @keyframes entrada {from {opacity:.65;transform:translateY(7px);} to {opacity:1;transform:translateY(0);}}
  @media (prefers-reduced-motion:reduce) {
    .st-key-panel_tema {animation:none;}
    .st-key-mapa_interactivo button {transition:none;}
  }
  @media (max-width:550px) {
    .ilustracion {height:310px;}
    .st-key-mapa_interactivo button {padding:.23rem .28rem;}
  }
  a:focus-visible,button:focus-visible {outline:3px solid #b93e31!important;outline-offset:3px;}
  div.stButton button, a[data-testid="stBaseLinkButton-secondary"] {min-height:44px;}
""" + estilos_mapa + "".join(f".st-key-parada_{k} button::after {{content:'✓';}}" for k in st.session_state.completados if k in POR_ID) + "</style>")


def vista_inicio() -> None:
    imagen("serie-original.jpg", "Derechos. Son tuyos. Defiéndelos.", "serie")
    st.title("Tus derechos en la comunidad")
    st.write("Vas a una entrevista para tu primer empleo y te dicen que ese trabajo es «solo para hombres». ¿Qué harías?")
    st.write("Explora siete casos como este. Cuando resuelvas los siete, se abre el reto de la cancha.")
    st.button("Comenzar recorrido →", type="primary", on_click=navegar, args=("mapa",))
    st.button("Cómo funciona", on_click=navegar, args=("ayuda",))
    st.caption("Puedes empezar por cualquier lugar y explorar a tu ritmo.")
    pie()


def vista_mapa() -> None:
    st.title("Mapa de la comunidad")
    st.write("Pulsa un lugar del mapa para explorar el derecho asociado.")
    completados = set(st.session_state.completados)
    with st.container(key="mapa_interactivo", gap=None):
        imagen("mapa-comunidad.webp", "Mapa costero de una comunidad con una plaza, una escuela, "
               "una oficina pública, un centro comunal, un tribunal, un empleo y hogares.", "ilustracion")
        for i, (t, (lugar, _, _, _)) in enumerate(zip(TEMAS, MAPA), 1):
            marca = " ✓" if t["id"] in completados else ""
            st.button(f"{i} · {lugar}", key=f"parada_{t['id']}",
                      help=t["nombre"] + (" · Actividad completada" if marca else ""),
                      on_click=navegar, args=("derecho", t["id"]))
    if completados:
        st.markdown("**✓ Las paradas con el sello violeta ya están completadas.**")
    if len(completados) == TOTAL:
        st.success("¡Completaste las siete actividades! Ya puedes abrir el reto de la cancha.")
    st.button("Abrir el reto de la cancha →" if len(completados) == TOTAL else "Ver mi progreso →", type="primary", on_click=navegar, args=("final",))
    c1, c2 = st.columns(2)
    with c1:
        st.button("← Inicio", on_click=navegar, args=("inicio",))
    with c2:
        st.button("Ayuda", on_click=navegar, args=("ayuda",))
    pie()


@st.cache_data
def ilustracion_parada(i: int, estado: str) -> str:
    from io import BytesIO
    from PIL import Image, ImageDraw

    centros = [(180,110),(500,108),(780,114),(180,315),(500,316),(780,318),(483,536)]
    if i == TOTAL:
        with Image.open(BASE / "images/cancha.webp") as cancha:
            escena = cancha.convert("RGB")
    else:
        x, y = centros[i]
        with Image.open(BASE / "images/mapa-comunidad.webp") as mapa:
            escena = mapa.crop((x-170, y-108, x+170, y+90)).resize((680,396), Image.Resampling.LANCZOS)
    dibujo = ImageDraw.Draw(escena)
    if estado == "revisar":
        # La barrera representa el obstáculo del caso.
        for pie in (262, 411):
            dibujo.rounded_rectangle((pie,270,pie+10,341),3,fill="#524c43")
        dibujo.rounded_rectangle((247,270,437,304),5,fill="#ffdc86",outline="#59483b",width=4)
        for inicio in range(256,405,35):
            dibujo.polygon([(inicio,300),(inicio+15,274),(inicio+28,274),(inicio+14,300)],fill="#974928")
    elif estado == "resuelta":
        dibujo.line([(105,75),(218,98),(340,104),(466,98),(578,72)],fill="#344e42",width=4)
        for j,(px,py) in enumerate([(135,82),(195,94),(255,99),(320,103),(385,102),(450,98),(515,87)]):
            dibujo.polygon([(px,py),(px+24,py+3),(px+10,py+29)],fill=["#be5c4c","#e6ab36","#307c75"][j%3])
        for px,py,ropa,piel in [(255,312,"#357874","#9d6547"),(299,323,"#a54d44","#684433"),(386,313,"#bc903b","#ac7657"),(432,322,"#475e81","#80503c")]:
            dibujo.ellipse((px-13,py+25,px+13,py+31),fill="#b9b99d")
            dibujo.rounded_rectangle((px-8,py+7,px+8,py+29),6,fill=ropa)
            dibujo.ellipse((px-7,py-6,px+7,py+8),fill=piel)
    salida = BytesIO()
    escena.save(salida,format="WEBP",quality=88)
    return b64encode(salida.getvalue()).decode("ascii")


def escena_del_barrio(i: int, estado: str, texto: str) -> None:
    lugar = "Cancha del barrio" if i == TOTAL else MAPA[i][0]
    parada = "Reto final" if i == TOTAL else f"Parada {i+1}"
    etiqueta = {"inicio":"Estás aquí", "revisar":"Hay una barrera", "resuelta":"La comunidad avanza"}[estado]
    detalle = {"inicio":"Vista del lugar en el mapa", "revisar":"Una valla bloquea el paso", "resuelta":"Vecinos reunidos bajo banderines"}[estado]
    arte = ilustracion_parada(i, estado)
    st.html(f'<section class="escena-barrio {estado}"><img src="data:image/webp;base64,{arte}" alt="{detalle}: {lugar}">'
            f'<div><small>{etiqueta} · {parada}</small><h3>{escape(lugar)}</h3><p>{escape(texto)}</p></div></section>')


def vista_derecho(tema_id: str) -> None:
    t = POR_ID[tema_id]
    i = IDS.index(tema_id)
    st.button("← Volver al mapa", icon=":material/map:", on_click=navegar, args=("mapa",))
    with st.container(key="panel_tema"):
        st.caption(f"Parada {i+1} de {TOTAL} · {t['lugar']}")
        st.title(t["nombre"])
        st.html(f'<div class="tarjeta" style="background:{t["color"]}">{escape(t["resumen"])}</div>')
    escena_del_barrio(i, "inicio", t["caso"])
    st.subheader("¿Qué harías aquí?")
    st.write(t["pregunta"])
    opciones = t["opciones"]
    quiz_key = f"quiz_{tema_id}"

    def comprobar() -> None:
        seleccion = st.session_state.get(quiz_key)
        st.session_state.respuestas[tema_id] = seleccion
        if seleccion == opciones[t["correcta"]] and tema_id not in st.session_state.completados:
            st.session_state.completados.append(tema_id)

    seleccion = st.radio("Elige una respuesta", opciones, index=None, key=quiz_key,
                         on_change=st.session_state.respuestas.pop, args=(tema_id, None))
    st.button("Comprobar respuesta", icon=":material/task_alt:", type="primary", key=f"comprobar_{tema_id}", on_click=comprobar)
    if tema_id in st.session_state.respuestas:
        registrada = st.session_state.respuestas[tema_id]
        if registrada is None:
            st.warning("Selecciona una respuesta antes de comprobar.")
        elif registrada == seleccion == opciones[t["correcta"]]:
            escena_del_barrio(i, "resuelta", "¡Correcto! " + t["feedback"])
        elif registrada == seleccion:
            escena_del_barrio(i, "revisar", "Inténtalo otra vez. " + t["pista"])
    if tema_id in st.session_state.completados:
        st.html(f'<div class="logro-barrio" role="status"><span class="sello-logro" aria-hidden="true">✓</span><div>¡Parada completada! {escape(MAPA[i][0])}<br>Ya llevas {len(st.session_state.completados)} de {TOTAL}.</div></div>')
    st.subheader("Tres ideas para recordar")
    for idea in t["ideas"]:
        st.markdown(f"- {idea}")
    with st.expander("Video y guías oficiales"):
        st.video(t["video"])
        st.write(t["nota_video"])
        st.caption("Activa CC en YouTube cuando el video ofrezca subtítulos. El resumen de esta parada recoge sus ideas principales.")
        st.link_button("Abrir video en YouTube ↗", t["video"])
        st.link_button("Guía educativa oficial (PDF) ↗", t["pdf"])
        nombre_bn = f"EA-DERECHOS-{i+1:02d}-{MAPA[i][3]}-BW.pdf"
        st.link_button("Versión para imprimir en blanco y negro (PDF) ↗",
                       EA + "wp-content/uploads/" + nombre_bn)
    with st.expander("Reflexión opcional (sin enviar datos personales)"):
        st.write(t["reflexion"])
        texto = st.text_area("Tu reflexión", max_chars=500,
                             key=f"reflexion_{tema_id}",
                             value=st.session_state.reflexiones.get(tema_id, ""))
        if st.button("Guardar solo durante esta sesión", key=f"guardar_{tema_id}"):
            if texto.strip():
                st.session_state.reflexiones[tema_id] = texto.strip()
                st.success("Reflexión guardada temporalmente en esta sesión.")
            else:
                st.warning("Escribe algo antes de guardar.")
    st.divider()
    c1, c2 = st.columns(2)
    with c1:
        st.button("← Mapa", icon=":material/map:", use_container_width=True, on_click=navegar, args=("mapa",),
                  key=f"atras_{tema_id}")
    with c2:
        if i < TOTAL - 1:
            st.button("Próximo derecho →", icon=":material/directions_walk:", use_container_width=True,
                      on_click=navegar, args=("derecho", IDS[i + 1]),
                      key=f"proximo_{tema_id}")
        else:
            st.button("Ver mi progreso →", icon=":material/flag:", use_container_width=True,
                      on_click=navegar, args=("final",),
                      key="ir_final")
    pie()


def vista_final() -> None:
    st.title("Tu recorrido de derechos")
    n = len(st.session_state.completados)
    if n == TOTAL:
        st.subheader("🏀 Reto final · La cancha del barrio")
        estado_cancha = "resuelta" if st.session_state.get("cancha_resuelta") else "inicio"
        escena_del_barrio(TOTAL, estado_cancha, "El municipio anuncia que va a cerrar la cancha donde juegas con tus panas. Nadie ha explicado por qué. ¿Cómo averiguarías qué pasó y harías que escuchen al barrio?")
        if st.session_state.get("cancha_resuelta"):
            st.success("🏀 🙌 ¡Resolviste el reto! Pedir los documentos te ayuda a entender la decisión. Reunirte con tus vecinos les permite llevar una propuesta al municipio.")
        else:
            with st.form("reto_cancha"):
                derechos = st.multiselect("Escoge los dos derechos que usarías para investigar y participar.",
                                          [t["nombre"] for t in TEMAS], max_selections=2)
                acciones = ["Compartir el anuncio como si ya supieras la razón del cierre.",
                            "Pedir los documentos del cierre y convocar una reunión para preparar una propuesta.",
                            "Esperar a que el municipio publique su decisión final."]
                accion = st.radio("¿Cuál sería tu primer plan?", acciones, index=None)
                enviar = st.form_submit_button("Comprobar mi plan", icon=":material/groups:")
            if enviar:
                esperados = {POR_ID[k]["nombre"] for k in ("informacion", "participacion")}
                if len(derechos) < 2 or accion is None:
                    st.warning("Escoge dos derechos y un plan para probar tu respuesta.")
                elif set(derechos) != esperados:
                    escena_del_barrio(TOTAL, "revisar", "Pista: uno te permite pedir documentos públicos. El otro te permite participar en decisiones del barrio. Puedes intentarlo otra vez.")
                elif accion != acciones[1]:
                    escena_del_barrio(TOTAL, "revisar", "Ya identificaste los derechos. Busca un plan que te ayude a verificar la razón del cierre y a presentar una propuesta.")
                else:
                    st.session_state.cancha_resuelta = True
                    st.rerun()
    else:
        st.info(f"Llevas {n} de {TOTAL} actividades. Resuelve las paradas pendientes para abrir el reto de la cancha.")
    for n, t in enumerate(TEMAS, start=1):
        if t["id"] in st.session_state.completados:
            st.html(f'<div class="logro-barrio"><span class="sello-logro" aria-hidden="true">✓</span><div>{n}. {escape(t["nombre"])} · Completada</div></div>')
        else:
            st.write(f"○ {n}. {t['nombre']} · Pendiente")
    st.subheader("Para continuar aprendiendo")
    st.write("Los siete videos y las guías se encuentran en la página original. Compartir información confiable también ayuda a defender derechos.")
    url = urlsplit(st.context.url or "")
    if url.scheme == "https" and url.hostname and url.hostname.endswith(".streamlit.app"):
        enlace = urlunsplit((url.scheme, url.netloc, url.path, "", ""))
        etiqueta = "Compartir este recorrido"
    else:
        enlace, etiqueta = FUENTE, "Compartir la serie original"
    st.link_button(etiqueta + " por WhatsApp ↗",
                   "https://wa.me/?text=" + quote("Conoce tus derechos " + enlace))
    st.code(enlace, language=None)
    c1, c2 = st.columns(2)
    with c1:
        st.button("← Volver al mapa", icon=":material/map:", use_container_width=True,
                  on_click=navegar, args=("mapa",))
    with c2:
        st.button("Volver al inicio", use_container_width=True,
                  on_click=navegar, args=("inicio",))
    pie()


def vista_ayuda() -> None:
    st.title("¿Cómo se usa esta aplicación?")
    st.markdown("""
1. Pulsa **Comenzar recorrido** para abrir el mapa.
2. Elige uno de los **siete lugares** en el mapa. Con teclado, usa Tab para llegar al lugar y Enter para abrirlo.
3. Lee el resumen. En **Video y guías oficiales** encontrarás el video y dos versiones de la guía.
4. Contesta la actividad y pulsa **Comprobar respuesta**.
5. Si la respuesta no es adecuada, revisa la explicación y vuelve a intentar.
6. Avanza al siguiente tema o regresa al mapa. La barra indica tu progreso.
7. Cuando completes siete actividades, abre el **reto de la cancha**.
""")
    st.info("No hace falta crear cuenta. El progreso y las reflexiones solo permanecen en la sesión abierta; no se envían a una base de datos.")
    st.button("← Volver al mapa", icon=":material/map:", on_click=navegar, args=("mapa",))
    pie()


def vista_acerca() -> None:
    st.title("Acerca de esta adaptación")
    st.write(
        "Esta experiencia educativa se diseñó para estudiantes de escuela superior "
        "de 15 a 18 años. Convierte los siete temas originales de la serie en "
        "un recorrido por una comunidad, con casos y preguntas de reflexión."
    )
    st.write(
        "La serie «Derechos. Son tuyos. Defiéndelos.» es una iniciativa educativa "
        "de Espacios Abiertos y el Centro de Periodismo Investigativo. "
        "Los resúmenes y ejercicios de este prototipo son adaptaciones académicas."
    )
    st.subheader("Organizaciones creadoras")
    c1, c2 = st.columns(2, gap="medium")
    with c1:
        imagen("logo-espacios-abiertos.png", "Logotipo de Espacios Abiertos", "marca")
        st.markdown("**Espacios Abiertos**")
        st.write("Organización que promueve la transparencia, el acceso a información pública y la participación ciudadana en Puerto Rico.")
        st.link_button("Visitar Espacios Abiertos ↗", EA)
    with c2:
        imagen("logo-cpi.png", "Logotipo del Centro de Periodismo Investigativo", "marca")
        st.markdown("**Centro de Periodismo Investigativo**")
        st.write("Medio sin fines de lucro que publica investigaciones periodísticas de interés público en Puerto Rico.")
        st.link_button("Visitar el CPI ↗", CPI)
    st.caption("Identidad, videos y guías de la serie original acreditados a sus titulares. El mapa y las actividades se crearon para la adaptación académica de Joxanniel Irizarry.")
    st.subheader("Acerca de la privacidad")
    st.write(
        "La aplicación no solicita nombres, correos, edad exacta ni contraseñas. "
        "El progreso solo se mantiene durante la sesión. Los videos y PDF "
        "abren recursos externos de sus respectivos proveedores."
    )
    st.caption("Se utilizó ChatGPT como apoyo para organizar el contenido, programar la aplicación, preparar el mapa, revisar los casos y probar el recorrido.")
    st.button("← Volver al inicio", on_click=navegar, args=("inicio",))
    st.link_button("Ver la serie original ↗", FUENTE)


# ---------------------------------------------------------------
# Router simple, con URL compartible para cada parada.
# ---------------------------------------------------------------
vista = st.query_params.get("vista", "inicio")
tema_id = st.query_params.get("tema", "derechos")
progreso()
if vista == "inicio":
    vista_inicio()
elif vista == "mapa":
    vista_mapa()
elif vista == "derecho" and tema_id in POR_ID:
    vista_derecho(tema_id)
elif vista == "final":
    vista_final()
elif vista == "ayuda":
    vista_ayuda()
elif vista == "acerca":
    vista_acerca()
else:
    st.warning("Esa sección no existe.")
    st.button("Volver al inicio", on_click=navegar, args=("inicio",))
