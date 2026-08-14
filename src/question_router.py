def detect_question_type(question):


    q=question.lower()



    if any(word in q for word in [

        "summary",
        "summarize",
        "chapter",
        "overview"

    ]):

        return "summary"



    if any(word in q for word in [

        "define",
        "what is",
        "meaning"

    ]):

        return "short"



    return "explanation"
