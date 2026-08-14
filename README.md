# Dynamic RAG

Dynamic RAG is a Streamlit research assistant that lets you upload a document, index it into a local Chroma vector database, and ask questions against the uploaded content. It supports both local Ollama models and Google Gemini.

## Features

- Upload and query `pdf`, `docx`, `txt`, `pptx`, and `csv` files
- Choose between `ollama` and `gemini` from the Streamlit sidebar
- Uses Chroma for local vector storage
- Routes questions into summary, short-answer, or explanation modes
- Uses different retrieval depth and response lengths based on the question type

## Project Structure

```text
.
├── app.py                  # Streamlit app
├── config.py               # Model, embedding, vector DB, and retrieval settings
├── requirements.txt        # Python dependencies
└── src/
    ├── file_loader.py      # Loads supported document formats
    ├── text_splitter.py    # Splits documents into chunks
    ├── embedding_router.py # Selects Ollama or Gemini embeddings
    ├── vector_db.py        # Creates and loads Chroma vector stores
    ├── retriever.py        # Builds retrievers
    ├── question_router.py  # Detects answer mode
    ├── llm_router.py       # Selects the LLM provider
    ├── ollama_llm.py       # Ollama LLM configuration
    ├── gemini_llm.py       # Gemini client configuration
    └── prompts.py          # Prompt templates
```

## Requirements

- Python 3.10+
- One of the following model providers:
  - Ollama installed and running locally
  - A Gemini API key

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Provider Configuration

### Ollama

Install Ollama, then pull the models used by the app:

```bash
ollama pull gemma:2b
ollama pull nomic-embed-text
```

Make sure Ollama is running before starting the app.

### Gemini

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

The Gemini model and embedding model are configured in `config.py`:

```python
GEMINI_MODEL = "gemini-2.5-flash-lite"
GEMINI_EMBEDDING_MODEL = "models/gemini-embedding-001"
```

## Run the App

```bash
streamlit run app.py
```

Then open the local Streamlit URL shown in the terminal.

## Usage

1. Select `ollama` or `gemini` in the sidebar.
2. Upload a supported document.
3. Wait for `Document Indexed`.
4. Ask a question in the text input.

The app saves uploaded files in `uploads/` and stores the Chroma vector database in `vectorstore/`.

## Question Modes

The app automatically chooses a response mode from the question text:

- `summary`: questions containing words like `summary`, `summarize`, `chapter`, or `overview`
- `short`: questions containing words like `define`, `what is`, or `meaning`
- `explanation`: all other questions

These modes control the prompt template, retrieval count, and response length.

## Configuration

Most runtime settings live in `config.py`:

- `OLLAMA_MODEL`
- `GEMINI_MODEL`
- `OLLAMA_EMBEDDING_MODEL`
- `GEMINI_EMBEDDING_MODEL`
- `VECTOR_DB_PATH`
- chunk sizes
- retrieval `top_k` values

## Troubleshooting

- If Ollama requests fail, confirm the Ollama app/server is running and the configured models have been pulled.
- If Gemini requests fail, confirm `.env` contains `GEMINI_API_KEY`.
- If PowerPoint loading fails, install any missing optional document parsing dependencies required by LangChain's `UnstructuredPowerPointLoader`.
- If answers seem stale after changing providers or documents, remove the local `vectorstore/` directory and index the document again.
