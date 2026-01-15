from fastapi import FastAPI
from fastapi import UploadFile, Query, Form
import pandas as pd
from pydantic import BaseModel, Field
import requests

app = FastAPI()

@app.post("/top-threats")
def foo(file: UploadFile):
    df = pd.read_csv(file.file)
    return len(df)

url = 'http://127.0.0.1:8000/top-threats'
file = {'file': open('terrorists_data.csv', 'rb')}

resp = requests.post(url=url, files=file)
print(resp.json())

# 1
df = pd.read_csv('terrorists_data.csv')
print(df)
# 2
df = df.groupby('danger_rate').value_counts(ascending=False)
print(df)

# 3
df = pd.read_csv('terrorists_data.csv')
print(df.head(5))

