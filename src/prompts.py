def summary_prompt(context,question):


    return f"""

You are an academic research assistant.


Create complete summary from document.


Use document information first.


Include:

- Introduction
- Main concepts
- Detailed explanation
- Examples
- Important points
- Conclusion


DOCUMENT:

{context}


QUESTION:

{question}

"""




def explanation_prompt(context,question):


    return f"""

You are a research assistant.


Explain topic deeply.


Structure:

1. Definition

2. Concept

3. Working

4. Example

5. Applications

6. Important points


DOCUMENT:

{context}


QUESTION:

{question}


"""




def short_prompt(context,question):


    return f"""

Answer shortly.


Use document context.


DOCUMENT:

{context}


QUESTION:

{question}

"""
