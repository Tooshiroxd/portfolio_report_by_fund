from io_utils.readers import read_excel_file

def load_raw_fica(file_name):

    df_temp = read_excel_file(
        file_name=file_name,
        normalize= True
    )

    return df_temp
