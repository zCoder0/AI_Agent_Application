from fastapi import FastAPI,UploadFile ,HTTPException
from .api.routes.upload import router
from .services.dataset_services import load_dataset
from pathlib import Path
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

@api.get("/load")
def load_file(dataset_id:str):
    df =load_dataset(dataset_id) 
    return {
        "detail":df.columns.to_list(),
    }

@api.get("/health")
def health_check():

    return {
        "status_code":200,
        "status":"healthy"
    } 

"127.0.0.1:/health/"
"127.0.0.1:/upload/"