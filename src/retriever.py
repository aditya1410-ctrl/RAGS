def get_retriever(
        database,
        top_k
):


    return database.as_retriever(

        search_kwargs={
            "k":top_k
        }

    )