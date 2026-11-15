from fastapi import FastAPI,UploadFile ,HTTPException
from .api.routes.upload import router
"""
RUN Command : uvicorn app.main:api --reload
"""

api = FastAPI(
    title="AI Data Analyst",
    version='1.0.0'
)
api.include_router(
    router
)


@api.get("/health")
def health_check():
    return {
        "status_code":200,
        "status":"healthy"
    } 

"127.0.0.1:/health/"
"127.0.0.1:/upload/"