import pandas as pd 



def profile_dataset(file_path:str):
    """ LLM Basic context of the uploaded file """

    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path) 

    elif file_path.endswith((".xlsx",".xls")):
        df = pd.read_excel(file_path)

    else:
        raise ValueError("Unsupported file format")

    profile ={
        "rows": df.shape[0],
        "columns": df.shape[1],
        "column_names": df.columns.to_list(),
        "data_types": { col:str(dtype) for col,dtype in df.dtypes.items() },
        "missing_values" : {col: int(count)  for col, count in df.isna().sum().items() } ,
        "numeric_summary" : df.describe().to_dict()
    }

    return profile
