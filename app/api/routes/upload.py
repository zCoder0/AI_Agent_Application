from fastapi import APIRouter, UploadFile, HTTPException
from pathlib import Path
from app.core.config import settings
import pandas as pd 
from io import BytesIO
from uuid import uuid4

router = APIRouter()

@router.post("/upload")
async def upload_dataset(file: UploadFile):

    """
        File upload -> save() -> load ()
    """         
    extension = Path(file.filename or "").suffix.lower()

    MAX_SIZE = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024 # convert MB size

    if extension not in ['.csv','.xlsx','.xls']:
        raise HTTPException(
            status_code= 400,
            detail="Only CSV, XLSX and XLS files support"
        )

    content = await file.read(MAX_SIZE + 1) # text , table -> numbers bytes(0,10,10) 

    if len(content) > MAX_SIZE:
        raise HTTPException(
            status_code=443,
            detail= "File size exceeds 20 MB"
        )

    try:
        if extension == ".csv":
            df = pd.read_csv(BytesIO(content)) #01010 -> readable -> csv_df 

        else: # excel
            df = pd.read_excel(BytesIO(content)) 
      
        if df.empty:
            raise ValueError("Dataset is empty")
        
    except Exception as e:
        print("Error : ",e)
        raise HTTPException(
            status_code= 400,
            detail="Inavid or unreadable dataset"
        ) 
    
    dataset_id = str(uuid4())

    file_path =settings.UPLOAD_DIR / f"{dataset_id}.{extension}" #eg :  # data/abdb343423.csv
    file_path.write_bytes(content)

    return {
        "dataset_id":dataset_id,
        "filename":file.filename,
        "rows":len(df),
        "columns":len(df.columns),
        "status":"uploaded"
    }

