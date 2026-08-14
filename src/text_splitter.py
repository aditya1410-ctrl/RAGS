from langchain_text_splitters import RecursiveCharacterTextSplitter



def split_documents(
        documents,
        chunk_size
):


    splitter = RecursiveCharacterTextSplitter(

        chunk_size=chunk_size,

        chunk_overlap=150

    )


    return splitter.split_documents(
        documents
    )