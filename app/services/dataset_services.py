from pathlib import Path 
import pandas as pd 
from uuid import UUID
from app.core.config import settings

def get_dataset_path(dataset_id:str):

    try:
        dataset_id = UUID(dataset_id) 
    except Exception as e:
        print("Error :",e)
        return ValueError("Invalid dataset ID") 

    
    for extenstion in {"csv","xlsx","xls"}:
                    #data/5725e783-a673-4c1a-97b0-422811aba544.csv
                    
        file_path = Path.cwd() /settings.UPLOAD_DIR / f"{dataset_id}.{extenstion}"

        if file_path.is_file():
            return file_path 

    raise FileNotFoundError("Dataset not found")


def load_dataset(dataset_id:str) :
    file_path = get_dataset_path(dataset_id)

    if file_path.suffix == ".csv":
        df = pd.read_csv(file_path)
    elif file_path.suffix in {".xlsx",".xls"}:
        df = pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file format")

    return df 