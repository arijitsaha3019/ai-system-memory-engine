
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="AI System Memory Engine")

memory_store = []

class QueryRequest(BaseModel):
    question: str

@app.post("/ingest")
async def ingest_file(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode("utf-8")
    memory_store.append(text)
    return {"status": "ingested", "size": len(text)}

@app.post("/query")
def query_system(request: QueryRequest):
    # Simple reasoning mock
    if not memory_store:
        return {"answer": "No data ingested yet."}
    
    combined_context = " ".join(memory_store)
    if request.question.lower() in combined_context.lower():
        return {"answer": "Relevant information found in system memory."}
    
    return {"answer": "No relevant information found."}

@app.get("/health")
def health():
    return {"status": "running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
