from datasets.raw_fica import load_raw_fica

def run_fica_pipeline():

    df_temp = load_raw_fica(
        file_name='Golf Holding FICA.xlsx'
    )

    return df_temp