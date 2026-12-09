import os
import pandas as pd
from config.paths import INPUT_FOLDER
from utils.helpers import normalize_headers

def read_excel_file(file_name, normalize= True, **kwargs):

    file_path = os.path.join(INPUT_FOLDER, file_name)

    try:

        df_temp = pd.read_excel(file_path, **kwargs)
        print(f'🧾🔍 Leyendo archivo → {file_name}\n')

        if normalize == True: 
            print(f'🪄 Normalizando encabezados…\n')
            df_temp = normalize_headers (
                df=df_temp)
            return df_temp

        else:
            print(f'📚 Archivo leído correctamente → {file_name}\n')
            return df_temp
        
    
    except FileNotFoundError:
        print(f'🚨 Archivo {file_name} no ha sido encontrado')
        return None

    except Exception as e:
        print(f'🚨 Archivo {file_name} presenta un error no identificado')
        return None