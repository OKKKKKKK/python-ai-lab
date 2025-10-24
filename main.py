from fastapi import FastAPI
from ai_chain import summarize_and_translate

app = FastAPI()

@app.get("/hello")
def hello():
    return {"message": "Hello, AI World!"}

@app.post("/process")
def process_text(text: str):
    """Takes text input, summarizes it, and translates it."""
    result = summarize_and_translate(text)
    return {"result": result}


""" 
curl https://api.openai.com/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer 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" \
  -d '{
    "model": "gpt-5-nano",
    "input": "write a haiku about ai",
    "store": true
  }'

 """