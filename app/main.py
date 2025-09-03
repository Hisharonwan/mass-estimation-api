from fastapi import FastAPI

app = FastAPI(title="Mass Estimation API")

@app.get("/healthz")

def health():
    return {"status": "ok"}

@app.get("/")

def root():
    return {"message": "Welcome to the Mass Estimation API"}
