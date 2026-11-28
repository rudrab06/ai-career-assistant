import os 
import pandas as pd 
import numpy as np
import faiss
from typing import TypedDict
from dotenv import load_dotenv
from langgraph.graph import StateGraph,START,END
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from sentence_transformers import SentenceTransformer

load_dotenv()

llm=ChatGroq(model="qwen/qwen3.8-27b",temperature=0.2)

df=pd.read_csv("/home/rudra/Downloads/ai_career_assistant/data/processed/cleaned_jobs.csv")
index=faiss.read_index("vectorstore/jobs.index")
embedding_model=SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

#lets define the statess
class CareerState(TypedDict):
    user_query:str
    retrieved_jobs:str
    final_answer:str


#lets create the nodess
def retrieved_jobs(state:CareerState):
    query=state["user_query"]
    query_embedding=embedding_model.encode([query])
    query_embedding=query_embedding.astype("float32")
    faiss.normalize_L2(query_embedding)


    distances,indices=index.search(query_embedding,5)
    retrieved_jobs=""
    for i,idx in enumerate(indices[0]):
        if idx==-1:
            continue
        job=df.iloc[idx]
        retrieved_jobs+=f"""
        Job {i+1}
        Title: {job['Title']}
        Company: {job['Company']}
        Location: {job['Location']}
        Description: {job['JobDescription']}
        Requirements: {job['JobRequirment']}
        Qualifications: {job['RequiredQual']}
        Similarity Score: {distances[0][i]:.3f}
        """

    return {
        "retrieved_jobs":retrieved_jobs
    }

#node 2 for generate answer
def generate_answer(state:CareerState):
    query=state["user_query"]
    jobs=state["retrieved_jobs"]
    prompt = f""" You are an AI Career Assistant.
    The user is looking for:{query}
    Here are the relevant job postings retrieved from our database:{jobs}
    Based only on the retrieved job postings:
    1. Recommend the most relevant jobs.
    2. Explain why each job matches the user's query.
    3. Mention important skills required.
    4. Identify skills the user may need to learn.
    Do not invent job postings or company details.
    If the retrieved information is insufficient, say so.
    Remember that these are historical job postings,
    not confirmed current vacancies.
    """
    response=llm.invoke(prompt)

    return{
        "final_answer":response.content
    }

graph=StateGraph(CareerState)
graph.add_node("retrieve_jobs",retrieved_jobs)
graph.add_node("generate_answer",generate_answer)
graph.add_edge(START,"retrieve_jobs")
graph.add_edge("retrieve_jobs","generate_answer")
graph.add_edge("generate_answer",END)

app=graph.compile()

def ask_career_assistant(user_query: str):
    result = app.invoke({
        "user_query": user_query,
        "retrieved_jobs": "",
        "final_answer": ""
    })

    return result["final_answer"]

if __name__ == "__main__":

    query = input("What kind of job are you looking for? ")
    answer = ask_career_assistant(query)
    print("\nCareer Assistant:")
    print(answer)
