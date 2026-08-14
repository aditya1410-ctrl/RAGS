import streamlit as st

import os


from src.file_loader import load_document

from src.text_splitter import split_documents

from src.embedding_router import get_embedding_model

from src.vector_db import create_vector_database

from src.rag_pipeline import ask_question



os.makedirs(
    "./uploads",
    exist_ok=True
)



st.set_page_config(
    page_title="Dynamic RAG"
)



st.sidebar.title(
    "AI Settings"
)



provider=st.sidebar.selectbox(

    "Choose Model",

    [
        "ollama",
        "gemini"
    ]

)



st.title(
"📚 Dynamic RAG Research Assistant"
)



file=st.file_uploader(

"Upload Document",

type=[
"pdf",
"docx",
"txt",
"pptx",
"csv"
]

)



if file:


    path="./uploads/"+file.name


    with open(path,"wb") as f:

        f.write(
            file.getbuffer()
        )


    docs=load_document(
        path
    )


    chunks=split_documents(
        docs,
        700
    )


    embeddings=get_embedding_model(
        provider
    )


    create_vector_database(

        chunks,

        embeddings

    )


    st.success(
        "Document Indexed"
    )




question=st.text_input(
"Ask Question"
)



if question:


    answer=ask_question(

        question,

        provider

    )


    st.write(answer)