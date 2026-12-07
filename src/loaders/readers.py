import os
from config.paths import INPUT_PATH
from utils.helpers import normalize_headers

def read_excel_file(file_name, normalize, **kwards):

    file_path = os.path.join(INPUT_PATH, file_name)

    try:

        print(f'🧾🔍 Leyendo archivo → {file_name}\n')

        if normalize: 

            print(f'🪄 Normalizando encabezados…\n')

            df_temp = normalize_headers (df_temp)

            print(f'📚 Archivo leído correctamente → {file_name}\n')
            return df_temp
        
    
    except FileNotFoundError:
        print(f'🚨 Archivo {file_name} no ha sido encontrado')

    except Exception as e:
        print(f'🚨 Archivo {file_name} presenta un error no identificado')
        return None