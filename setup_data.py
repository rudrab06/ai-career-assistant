import pandas as pd 
import os 

df=pd.read_csv("/home/rudra/Downloads/ai_career_assistant/archive/data job posts.csv")

print("orig dataset:",df.shape)
df=df[["jobpost","Title","Company","Location","JobDescription","JobRequirment","RequiredQual"]]
df=df.drop_duplicates(subset=["jobpost"])

df = df[
    (df["Title"].str.strip() != "") &
    (
        (df["JobDescription"].str.strip() != "") |
        (df["JobRequirment"].str.strip() != "") |
        (df["RequiredQual"].str.strip() != "")
    )
]

#now create one combined text colunns 
df["job_text"] = (
    "Job Title: " + df["Title"] +
    "\nCompany: " + df["Company"] +
    "\nLocation: " + df["Location"] +
    "\nDescription: " + df["JobDescription"] +
    "\nRequirements: " + df["JobRequirment"] +
    "\nQualifications: " + df["RequiredQual"]
)

os.makedirs("data/processed",exist_ok=True)
df.to_csv("data/processed/cleaned_jobs.csv",index=False)