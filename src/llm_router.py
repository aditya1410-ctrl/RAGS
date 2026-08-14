from src.ollama_llm import get_ollama_llm


from src.gemini_llm import get_gemini_llm




def get_llm(provider,mode):


    if provider=="ollama":


        return get_ollama_llm(
            mode
        )



    elif provider=="gemini":


        return get_gemini_llm()



    else:

        raise Exception(
            "Invalid LLM"
        )
