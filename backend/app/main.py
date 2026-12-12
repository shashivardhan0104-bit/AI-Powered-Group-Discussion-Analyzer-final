from fastapi import FastAPI

app = FastAPI(title="Group Discussion Analyzer API")

@app.get("/health")
def health_check():
    return {"status": "ok"}
