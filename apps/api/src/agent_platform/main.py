from fastapi import FastAPI

app = FastAPI(title="Agent Platform")


@app.get("/health")
def health():
    return {"status": "ok"}
