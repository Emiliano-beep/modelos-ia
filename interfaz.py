
import streamlit as st

from RAG.sinrag import SinRag
from RAG.cargar_documento import CargarDocumento
from RAG.dividir_chunks import DividirChunks
from RAG.embeddings import CompraradorEmbeddings
from RAG.buscar import Buscar
from RAG.ragcompleto import ModeloRAG


# ==========================================
# CONFIGURACIÓN
# ==========================================

st.set_page_config(
    page_title="NEXUS AI | RAG",
    page_icon="",
    layout="wide"
)


# ==========================================
# ESTILOS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #101827;
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background: #172338;
    border-right: 1px solid #263750;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: white;
}

.subtitle {
    color: #91A6C5;
    font-size: 15px;
}

.stButton button {
    background: #2878E8;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: 600;
}

.stButton button:hover {
    background: #1764CA;
    color: white;
}

.stChatInput textarea {
    background: #1C2A40 !important;
    color: white !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# CARGAR MODELOS
# ==========================================

@st.cache_resource
def cargar_rag():
    return ModeloRAG()


@st.cache_resource
def cargar_sin_rag():
    return SinRag()


@st.cache_resource
def cargar_busqueda():
    return Buscar()


# ==========================================
# HISTORIAL INDEPENDIENTE
# ==========================================

for nombre in ["chat_sinrag", "chat_busqueda", "chat_rag"]:
    if nombre not in st.session_state:
        st.session_state[nombre] = []


# ==========================================
# BARRA LATERAL
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:20px 5px;">
        <h2>NEXUS AI</h2>
        <p style="color:#91A6C5;font-size:12px;">
            INTELLIGENT RAG ASSISTANT
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### MENÚ PRINCIPAL")

    opcion = st.radio(
        "Selecciona una opción:",
        [
            "1. Modelo sin conocimientos",
            "2. Cargar documentos",
            "3. Dividir documentos en chunks",
            "4. Embeddings",
            "5. Almacén vectorial y búsqueda",
            "6. RAG completo",
            "7. Salir"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### INFORMACIÓN")
    st.caption("Sistema de recuperación y generación aumentada.")
    st.caption("Motor: Ollama")
    st.caption("Framework: LangChain")

    st.divider()
    st.caption("NEXUS AI · Versión 1.0")


# ==========================================
# ENCABEZADO
# ==========================================

st.markdown(
    '<div class="main-title">Asistente Inteligente</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Sistema de inteligencia artificial RAG</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# FUNCIÓN PARA MOSTRAR CHAT
# ==========================================

def mostrar_chat(historial, nombre, funcion):

    for mensaje in historial:
        with st.chat_message(mensaje["rol"]):
            st.markdown(mensaje["contenido"])

            if "fuentes" in mensaje:
                with st.expander("Consultar fuentes"):
                    st.write(mensaje["fuentes"])

    pregunta = st.chat_input("Escribe tu pregunta aquí...", key=nombre)

    if pregunta:

        historial.append({
            "rol": "user",
            "contenido": pregunta
        })

        with st.chat_message("user"):
            st.markdown(pregunta)

        with st.chat_message("assistant"):

            with st.spinner("La IA está procesando tu pregunta..."):

                try:
                    respuesta, fuentes = funcion(pregunta)

                    st.markdown(respuesta)

                    if fuentes:
                        with st.expander("Consultar fuentes"):
                            st.write(fuentes)

                    historial.append({
                        "rol": "assistant",
                        "contenido": respuesta,
                        "fuentes": fuentes
                    })

                except Exception as error:
                    st.error(f"Error: {error}")

                    historial.append({
                        "rol": "assistant",
                        "contenido": f"Error al procesar la pregunta: {error}"
                    })


# ==========================================
# OPCIÓN 1: MODELO SIN CONOCIMIENTOS
# ==========================================

if opcion == "1. Modelo sin conocimientos":

    st.subheader("Modelo sin conocimientos")
    st.caption("Chat directo con Ollama, sin consultar documentos.")

    def responder_sin_rag(pregunta):

        modelo = cargar_sin_rag()

        respuesta = modelo.chat_model.invoke(pregunta)

        return respuesta.content, None

    col1, col2 = st.columns([5, 1])

    with col2:
        if st.button("Nuevo chat", key="nuevo1"):
            st.session_state.chat_sinrag = []
            st.rerun()

    mostrar_chat(
        st.session_state.chat_sinrag,
        "pregunta_sinrag",
        responder_sin_rag
    )


# ==========================================
# OPCIÓN 2: CARGAR DOCUMENTOS
# ==========================================

elif opcion == "2. Cargar documentos":

    st.subheader("Cargar documentos")
    st.write("Carga el documento PDF configurado en el sistema.")

    if st.button("Cargar PDF"):

        try:
            cargador = CargarDocumento()

            with st.spinner("Cargando documento..."):
                documentos = cargador.cargar()

            st.success(f"Se cargaron {len(documentos)} páginas.")

            for i, documento in enumerate(documentos[:3]):
                with st.expander(f"Página {i + 1}"):
                    st.write(documento.page_content[:1000])

            if len(documentos) > 3:
                st.caption("Se muestran solamente las primeras 3 páginas.")

        except Exception as error:
            st.error(f"Error: {error}")


# ==========================================
# OPCIÓN 3: DIVIDIR DOCUMENTOS
# ==========================================

elif opcion == "3. Dividir documentos en chunks":

    st.subheader("Dividir documentos en fragmentos")

    st.write("Divide el contenido del PDF en fragmentos pequeños.")

    if st.button("Dividir documento"):

        try:
            divisor = DividirChunks()

            with st.spinner("Dividiendo documentos..."):
                fragmentos = divisor.dividir()

            st.success(f"Se generaron {len(fragmentos)} fragmentos.")

            for i, fragmento in enumerate(fragmentos[:5]):

                pagina = fragmento.metadata.get("page", 0) + 1

                with st.expander(f"Fragmento {i} | Página {pagina}"):
                    st.write(fragmento.page_content)

            if len(fragmentos) > 5:
                st.caption("Se muestran solamente los primeros 5 fragmentos.")

        except Exception as error:
            st.error(f"Error: {error}")


# ==========================================
# OPCIÓN 4: EMBEDDINGS
# ==========================================

elif opcion == "4. Embeddings":

    st.subheader("Embeddings")

    st.write("Convierte textos en vectores numéricos y compara su significado.")

    if st.button("Comparar embeddings"):

        try:
            embeddings = CompraradorEmbeddings()

            with st.spinner("Calculando embeddings..."):

                embeddings.embeddings.embed_documents([
                    "El retraso en la entrega de un equipo se castiga con suspensión.",
                    "El laboratorio abre de lunes a viernes de 8 a 20 horas.",
                    "El servidor de GPU se reserva con 48 horas de anticipación.",
                    "La receta lleva harina, huevo y azúcar."
                ])

                frases = [
                    "El retraso en la entrega de un equipo se castiga con suspensión.",
                    "El laboratorio abre de lunes a viernes de 8 a 20 horas.",
                    "El servidor de GPU se reserva con 48 horas de anticipación.",
                    "La receta lleva harina, huevo y azúcar."
                ]

                pregunta = "¿Qué pasa si devuelvo la laptop tarde?"

                vectores = embeddings.embeddings.embed_documents(frases)
                vector_pregunta = embeddings.embeddings.embed_query(pregunta)

                resultados = [
                    (
                        embeddings.similitud_coseno(vector_pregunta, vector),
                        frase
                    )
                    for vector, frase in zip(vectores, frases)
                ]

                resultados.sort(reverse=True)

            st.success("Comparación realizada.")

            st.info(f"Pregunta: {pregunta}")

            st.write(
                f"El vector de la pregunta contiene {len(vector_pregunta)} números."
            )

            st.write("Primeros 5 valores:")
            st.code(str([round(v, 4) for v in vector_pregunta[:5]]))

            st.markdown("### Similitud con cada frase")

            for similitud, frase in resultados:
                st.write(f"**Similitud: {similitud:.3f}**")
                st.write(frase)
                st.progress(max(0.0, min(1.0, similitud)))

        except Exception as error:
            st.error(f"Error: {error}")


# ==========================================
# OPCIÓN 5: BÚSQUEDA SEMÁNTICA CON CHAT
# ==========================================

elif opcion == "5. Almacén vectorial y búsqueda":

    st.subheader("Búsqueda semántica")
    st.caption("Pregunta y encuentra información relacionada en tus documentos.")

    def responder_busqueda(pregunta):

        buscar = cargar_busqueda()
        indice = buscar.obtener_indice()

        resultados = indice.similarity_search_with_score(
            pregunta,
            k=3
        )

        if not resultados:
            return "No se encontró información relacionada.", None

        respuesta = ""

        for posicion, (fragmento, puntaje) in enumerate(resultados, start=1):

            pagina = fragmento.metadata.get("page", 0) + 1

            respuesta += (
                f"### Resultado {posicion}\n"
                f"**Similitud:** {puntaje:.3f}\n\n"
                f"**Página:** {pagina}\n\n"
                f"{fragmento.page_content}\n\n"
                "---\n\n"
            )

        fuentes = "Páginas: " + ", ".join(
            str(fragmento.metadata.get("page", 0) + 1)
            for fragmento, puntaje in resultados
        )

        return respuesta, fuentes

    col1, col2 = st.columns([5, 1])

    with col2:
        if st.button("Nuevo chat", key="nuevo5"):
            st.session_state.chat_busqueda = []
            st.rerun()

    mostrar_chat(
        st.session_state.chat_busqueda,
        "pregunta_busqueda",
        responder_busqueda
    )


# ==========================================
# OPCIÓN 6: RAG COMPLETO CON CHAT
# ==========================================

elif opcion == "6. RAG completo":

    st.subheader("RAG completo")
    st.caption("Consulta tus documentos y recibe respuestas generadas por IA.")

    def responder_rag(pregunta):

        rag = cargar_rag()

        fragmentos = rag.recuperar(pregunta)

        contexto = "\n\n".join(
            f.page_content for f in fragmentos
        )

        respuesta = rag.cadena.invoke({
            "contexto": contexto,
            "pregunta": pregunta
        })

        paginas = sorted({
            f.metadata.get("page", 0) + 1
            for f in fragmentos
        })

        fuentes = (
            "Páginas: " + ", ".join(map(str, paginas))
            if paginas
            else "No se encontraron fuentes."
        )

        return respuesta.content, fuentes

    col1, col2 = st.columns([5, 1])

    with col2:
        if st.button("Nuevo chat", key="nuevo6"):
            st.session_state.chat_rag = []
            st.rerun()

    mostrar_chat(
        st.session_state.chat_rag,
        "pregunta_rag",
        responder_rag
    )


# ==========================================
# OPCIÓN 7: SALIR
# ==========================================

elif opcion == "7. Salir":

    st.subheader("Salir de NEXUS AI")

    st.info(
        "Para detener completamente el servidor, "
        "presiona Ctrl + C en la terminal de VS Code."
    )

    st.caption("Gracias por utilizar NEXUS AI.")

