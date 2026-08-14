from functools import lru_cache


from langchain_chroma import Chroma


from config import VECTOR_DB_PATH




def create_vector_database(
        documents,
        embeddings
):


    db = Chroma.from_documents(

        documents,

        embedding=embeddings,

        persist_directory=VECTOR_DB_PATH

    )


    return db





@lru_cache(maxsize=2)
def load_vector_database(
        provider,
        embeddings
):


    return Chroma(

        persist_directory=VECTOR_DB_PATH,

        embedding_function=embeddings

    )
