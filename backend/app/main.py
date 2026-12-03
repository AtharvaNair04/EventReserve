from fastapi import FastAPI
app = FastAPI(title="EventReserve")

@app.get("/")
def root():
    return {"message": "Welcome to EventReserve"}

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "EventReserve",
    }