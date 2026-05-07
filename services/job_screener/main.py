from fastapi import FastAPI
from routers.matching import router as matching_router
# from routers.classifier import router as classifier_router
app = FastAPI(title="Job Screener")

app.include_router(matching_router)
# app.include_router(classifier_router)

@app.get("/healthcheck")
async def healthcheck():
    return {"status": "ok"}