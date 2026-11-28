import pandas as pd
import numpy as np 
import faiss
import os 

from sentence_transformers import SentenceTransformer

#loading the clesn data
df=pd.read_csv("/home/rudra/Downloads/ai_career_assistant/data/processed/cleaned_jobs.csv")
print("Jobs loaded: ",len(df))

#loading the embedding model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

#converting description into embed

df["job_text"]=df["job_text"].fillna("").astype(str)
job_texts=df["job_text"].tolist()
embeddings=model.encode(job_texts,convert_to_numpy=True)

#faiss expects float32
embeddings=embeddings.astype("float32")

faiss.normalize_L2(embeddings)

dimension=embeddings.shape[1]
index=faiss.IndexFlatIP(dimension)

index.add(embeddings)

os.makedirs("vectorstore",exist_ok=True)
faiss.write_index(index,"vectorstore/jobs.index")

print("\nembeddings done!!!")
print("total vectors:",index.ntotal)
print("embedding dimension:",dimension)
print("index saved")