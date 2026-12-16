from fastapi import FastAPI

app = FastAPI(
    title="OpenCarHistory Engine",
    description="Vehicle history data processing engine",
    version="0.1.0",
)


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "service": "opencarhistory-engine",
        "version": "0.1.0",
    }
