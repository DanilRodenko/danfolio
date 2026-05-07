from fastapi import FastAPI
from routers.matching import router as matching_router
# from routers.classifier import router as classifier_router
from routers.resume import router as cv_parse_router
from routers.job import router as job_router
from routers.advisor import router as advisor_router
app = FastAPI(title="Job Screener")

app.include_router(matching_router)
# app.include_router(classifier_router)
app.include_router(cv_parse_router)
app.include_router(job_router)
app.include_router(advisor_router)

@app.get("/healthcheck")
async def healthcheck():
    return {"status": "ok"}