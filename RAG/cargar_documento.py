from langchain_community.document_loaders import PyPDFLoader
from RAG.config import RUTA_PDF

class CargarDocumento(object):
    def __init__(self):
        self.loader = PyPDFLoader(RUTA_PDF)

    def cargar(self):
        documentos = self.loader.load()
        print(f"Se han cargado {len(documentos)} documentos (uno por pagina).")

        return documentos
        """  
        for doc in documentos:
            print("-" * 60)
            print("Metadata:", doc.metadata)
            print(f"Caracteres: {len(doc.page_content)}")
            print("Inicio del texto:")
            print(doc.page_content[:200], "...")
        """
