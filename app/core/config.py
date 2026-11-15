from dotenv import load_dotenv
import os 
from pathlib import Path
load_dotenv()

class Settings:

    API_KEY :str = os.getenv("API_KEY") 
    MODEL_NAME : str = os.getenv("MODEL_NAME")
    MAX_UPLOAD_SIZE_MB: int =  20 

    UPLOAD_DIR:str = Path("data")


# object 
settings = Settings()
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)