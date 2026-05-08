from fastapi import FastAPI
from routers.extract import router as extract_router

app = FastAPI(title="ScanReceipt")

app.include_router(extract_router)

@app.get("/healthcheck")
async def healthcheck():
    return {"status": "ok"}