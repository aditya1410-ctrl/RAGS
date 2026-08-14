from functools import lru_cache


from langchain_ollama import OllamaLLM


from config import OLLAMA_MODEL



@lru_cache(maxsize=3)
def get_ollama_llm(mode):


    if mode=="summary":

        tokens=1200


    elif mode=="short":

        tokens=200


    else:

        tokens=600



    return OllamaLLM(

        model=OLLAMA_MODEL,

        temperature=0.2,

        num_predict=tokens

    )
