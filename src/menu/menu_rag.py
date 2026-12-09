from RAG.sinrag import SinRag
from RAG.cargar_documento import CargarDocumento
from RAG.dividir_chunks import DividirChunks
from RAG.embeddings import CompraradorEmbeddings
from RAG.buscar import Buscar
from RAG.ragcompleto import ModeloRAG

class MenuRag(object):
    def __init__(self):
        pass

    def display_menu(self):
        print("=== Menú RAG ===")
        print("1. Modelo sin conocimientos")
        print("2. Cargar Documentos")
        print("3. Dividir Documentos en fragmentos o chunks")
        print("4. Embending: Convertir fragmentos a numeros")
        print("5. Alacen vectorial y busquedas semantica")
        print("6. RAG completo: recuperar + generar")
        print("7. Exit")

    def handle_choice(self, choice):
        if choice == "1":
            sin_rag = SinRag()
            pregunta=""
            respuesta = sin_rag.preguntar(pregunta)
            print(respuesta)
        elif choice == "2":
            cargar_doc = CargarDocumento()
            cargar_doc.cargar()
        elif choice == "3":
            dividir_chunks = DividirChunks()
            dividir_chunks.dividir()
        elif choice == "4":
            embeddings = CompraradorEmbeddings()
            embeddings.comparar()
        elif choice == "5":
            buscar = Buscar()
            buscar.buscar()
        elif choice == "6":
            rag = ModeloRAG()
            rag.generar_respuesta()
        elif choice == "7":
            print("Saliendo del menú RAG...")
            return False
        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")
        return True