import json
import os

from langchain_ollama import ChatOllama
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)


class ModeloMemoriaJSON:

    def __init__(self):
        self.modelo = ChatOllama(
            model="qwen2.5:3b",
            temperature=0.1
        )

        # 1. Crear ruta del archivo JSON
        ruta = os.path.join(
            os.path.dirname(__file__),
            "../../memoria/historial.json"
        )

        self.archivo = os.path.abspath(ruta)

        os.makedirs(os.path.dirname(self.archivo), exist_ok=True)

        # 2. Cargar historial de mensajes
        self.historial = self.cargar_memoria()

    # 3. Cargar memoria
    def cargar_memoria(self):

        if os.path.exists(self.archivo):

            with open(self.archivo, "r", encoding="utf-8") as archivo:

                datos = json.load(archivo)

                historial = []

                for mensaje in datos["historial"]:

                    if mensaje["rol"] == "system":
                        historial.append(
                            SystemMessage(content=mensaje["contenido"])
                        )

                    elif mensaje["rol"] == "user":
                        historial.append(
                            HumanMessage(content=mensaje["contenido"])
                        )

                    elif mensaje["rol"] == "assistant":
                        historial.append(
                            AIMessage(content=mensaje["contenido"])
                        )

                print("Memoria recuperada correctamente.")

                return historial

        # Crear historial inicial
        return [
            SystemMessage(
                content="Eres un asistente que responde en español."
            )
        ]

    # 4. Guardar memoria en JSON
    def guardar_memoria(self):

        datos = {
            "historial": []
        }

        for mensaje in self.historial:

            if isinstance(mensaje, SystemMessage):
                rol = "system"

            elif isinstance(mensaje, HumanMessage):
                rol = "user"

            elif isinstance(mensaje, AIMessage):
                rol = "assistant"

            else:
                continue

            datos["historial"].append({
                "rol": rol,
                "contenido": mensaje.content
            })

        with open(self.archivo, "w", encoding="utf-8") as archivo:

            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False
            )

    # 5. Generar respuesta
    def generar_respuesta(self):

        while True:

            pregunta = input("\nUsuario:")

            if pregunta.lower() == "salir":
                break

            # Agregar pregunta al historial
            self.historial.append(
                HumanMessage(content=pregunta)
            )

            # Enviar conversación completa al modelo
            respuesta = self.modelo.invoke(self.historial)

            # Mostrar respuesta
            print("IA:", respuesta.content)

            # Guardar respuesta en historial
            self.historial.append(respuesta)

            # Guardar conversación en JSON
            self.guardar_memoria()
