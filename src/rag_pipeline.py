from src.embedding_router import get_embedding_model


from src.vector_db import load_vector_database


from src.retriever import get_retriever


from src.question_router import detect_question_type


from src.prompts import *


from src.llm_router import get_llm


from config import *





def ask_question(
        question,
        provider,
        document_available=True
):


    mode=detect_question_type(
        question
    )



    llm=get_llm(
        provider,
        mode
    )



    # ==============================
    # No document
    # ==============================


    if document_available==False:



        prompt=f"""

Answer the question.

If you know answer,
give correct answer.

Question:

{question}

"""


        if provider=="ollama":

            return llm.invoke(
                prompt
            )



        else:

            response=llm.models.generate_content(

                model=GEMINI_MODEL,

                contents=prompt,

                config={

                    "temperature":0.2,

                    "max_output_tokens":700

                }

            )


            return response.text




    # ==============================
    # RAG MODE
    # ==============================


    embeddings=get_embedding_model(
        provider
    )


    db=load_vector_database(

        provider,

        embeddings

    )


    if mode=="summary":

        top_k=SUMMARY_TOP_K


    elif mode=="short":

        top_k=SHORT_TOP_K


    else:

        top_k=EXPLANATION_TOP_K



    retriever=get_retriever(

        db,

        top_k

    )


    docs=retriever.invoke(
        question
    )


    context="\n\n".join(

        d.page_content

        for d in docs

    )



    if mode=="summary":

        prompt=summary_prompt(
            context,
            question
        )


    elif mode=="short":

        prompt=short_prompt(
            context,
            question
        )


    else:

        prompt=explanation_prompt(
            context,
            question
        )



    if provider=="ollama":


        answer=llm.invoke(
            prompt
        )



    else:


        response=llm.models.generate_content(

            model=GEMINI_MODEL,

            contents=prompt,

            config={

                "temperature":0.2,

                "max_output_tokens":800

            }

        )


        answer=response.text



    return answer
