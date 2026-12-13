import pandas as pd 

from config.formats import FICA_STYLE_CONFIG
from src.io_utils.exports import export_to_excel
from datasets.raw_fica import load_raw_fica
from transformers.fica_transformers import (
    filter_by_balance_type,
    select_relevant_columns,
    cast_columns_type,
    get_quantity_by_type,
    rename_and_order_fica_columns
)
from src.utils.excel import (
    df_to_worksheet,
    format_worksheet
)

def run_fica_pipeline(
        file_name: str ='Golf Holding FICA.xlsx',
        type_balance: int = 1
):

#--------------------------------------------------
# Load complete input data and transform to dataframe
#--------------------------------------------------

    df_temp = load_raw_fica(file_name=file_name)
    df_temp = select_relevant_columns(raw_fica=df_temp)

    df_temp = filter_by_balance_type(
        fica=df_temp,
        type_balance=type_balance
    )

    df_temp = cast_columns_type(fica=df_temp)
    df_temp = get_quantity_by_type(fica=df_temp)
    df_temp = rename_and_order_fica_columns(fica=df_temp)

    return df_temp

def generate_fica_report(
        input_file: str = 'Golf Holding FICA.xlsx',
        output_file: str = 'Reporte FICA.xlsx',
        type_balance: int = 1 
) -> bool:

    df_fica = run_fica_pipeline(
        file_name=input_file,
        type_balance=type_balance
    )

    ws = df_to_worksheet(df=df_fica, sheet_name='FICA')
    ws = format_worksheet(ws=ws, **FICA_STYLE_CONFIG)

    return export_to_excel(wb=ws.parent, name=output_file)