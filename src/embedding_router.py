from functools import lru_cache


from langchain_ollama import OllamaEmbeddings


from langchain_google_genai import GoogleGenerativeAIEmbeddings


from config import (
    OLLAMA_EMBEDDING_MODEL,
    GEMINI_EMBEDDING_MODEL
)



@lru_cache(maxsize=2)
def get_embedding_model(provider):


    print(
        "Loading embedding:",
        provider
    )


    if provider=="ollama":


        return OllamaEmbeddings(

            model=OLLAMA_EMBEDDING_MODEL

        )



    elif provider=="gemini":


        return GoogleGenerativeAIEmbeddings(

            model=GEMINI_EMBEDDING_MODEL,

            task_type="retrieval_document"

        )



    else:

        raise Exception(
            "Invalid embedding provider"
        )
