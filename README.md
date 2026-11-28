<div align="center">

# 💼 AI Career Assistant

**Tell it the job you want. It finds matching postings, explains why they fit, and tells you what to learn next.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FAISS](https://img.shields.io/badge/FAISS-0467DF?style=for-the-badge)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

</div>

---

## ✨ What it does

- 🔎 **Semantic job search** over ~19,000 job postings — it matches meaning, not just keywords
- 🧠 **Explains every match** — why the job fits your query
- 🛠️ **Skill gap hints** — skills required and what you may need to learn
- 💬 **Chat interface** built with Streamlit
- 🚫 **No made-up jobs** — answers use only the retrieved postings

> **Example:** *"Python developer with machine learning experience"* → top 5 closest postings + a recommendation for each.

---

## 🏗️ How it works

```mermaid
flowchart LR
    A[Your query] --> B[Sentence embedding<br/>all-MiniLM-L6-v2]
    B --> C[(FAISS index<br/>18,892 jobs)]
    C --> D[Top 5 similar jobs]
    D --> E[LLM on Groq]
    E --> F[Recommendations + skills to learn]
```

| Step | File | What happens |
|------|------|--------------|
| 1 | `setup_data.py` | Cleans the raw job postings CSV |
| 2 | `create_embeddings.py` | Turns every job into a 384-d vector and builds the FAISS index |
| 3 | `assistant.py` | LangGraph pipeline: retrieve jobs → generate the answer |
| 4 | `main.py` | Streamlit chat interface |

---

## 🧰 Tech stack

| | |
|---|---|
| **Embeddings** | sentence-transformers (`all-MiniLM-L6-v2`) |
| **Vector search** | FAISS (cosine similarity via normalized inner product) |
| **Orchestration** | LangGraph + LangChain |
| **LLM** | Groq |
| **UI** | Streamlit |
| **Data** | pandas |

---

## 🚀 Run it locally

**1. Install**

```bash
git clone https://github.com/rudrab06/ai-career-assistant.git
cd ai-career-assistant
uv sync
```

**2. Add your Groq key** — create a `.env` file:

```
GROQ_API_KEY=your_key_here
```

**3. Add the data** — put the job postings CSV at `archive/data job posts.csv`.

**4. Build and launch**

```bash
uv run python setup_data.py
uv run python create_embeddings.py
uv run streamlit run main.py
```

Then open **http://localhost:8501** 🎉

> 💡 The scripts currently use absolute paths (`/home/rudra/Downloads/ai_career_assistant/...`). Change them to your own project folder before running.

---

## 📁 Project structure

```
ai-career-assistant/
├── setup_data.py          # clean raw data
├── create_embeddings.py   # build FAISS index
├── assistant.py           # LangGraph retrieval + answer pipeline
├── main.py                # Streamlit UI
├── pyproject.toml         # dependencies
└── .env                   # your API key (not committed)
```

---

> ⚠️ Results come from **historical** job postings, not confirmed current vacancies.
