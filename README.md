# AI Career Assistant

Describe the job you want, and get matching job postings with an explanation of why they fit and which skills to learn.

## How it works

1. `setup_data.py` cleans the raw job postings CSV.
2. `create_embeddings.py` turns each job into a vector (all-MiniLM-L6-v2) and stores them in a FAISS index.
3. `assistant.py` finds the 5 most similar jobs to your query and asks an LLM (Groq) to recommend them, using a LangGraph pipeline.
4. `main.py` is the Streamlit chat interface.

## Tech

Python, FAISS, sentence-transformers, LangGraph, LangChain + Groq, Streamlit

## Run it

```bash
uv sync
```

Create a `.env` file:

```
GROQ_API_KEY=your_key_here
```

Then:

```bash
uv run python setup_data.py
uv run python create_embeddings.py
uv run streamlit run main.py
```

Open http://localhost:8501

> The results come from historical job postings, not current vacancies.
