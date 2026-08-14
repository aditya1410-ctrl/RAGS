from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader,
    CSVLoader,
    UnstructuredPowerPointLoader
)



def load_document(path):


    if path.endswith(".pdf"):

        loader = PyPDFLoader(path)


    elif path.endswith(".txt"):

        loader = TextLoader(path)


    elif path.endswith(".docx"):

        loader = Docx2txtLoader(path)


    elif path.endswith(".csv"):

        loader = CSVLoader(path)


    elif path.endswith(".pptx"):

        loader = UnstructuredPowerPointLoader(path)


    else:

        raise Exception(
            "Unsupported file"
        )


    return loader.load()