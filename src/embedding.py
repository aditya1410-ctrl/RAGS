from langchain_ollama import OllamaEmbeddings

from langchain_google_genai import GoogleGenerativeAIEmbeddings


from config import (
    OLLAMA_EMBEDDING_MODEL,
    GEMINI_EMBEDDING_MODEL
)



def get_embedding_model(provider):


    if provider=="ollama":


        return OllamaEmbeddings(

            model=OLLAMA_EMBEDDING_MODEL

        )



    elif provider=="gemini":


        return GoogleGenerativeAIEmbeddings(

            model=GEMINI_EMBEDDING_MODEL

        )



    else:

        raise Exception(
            "Invalid provider"
        )