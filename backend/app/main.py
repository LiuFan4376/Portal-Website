from fastapi import FastAPI

app = FastAPI(title="AI Portal API")


@app.get("/api/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
