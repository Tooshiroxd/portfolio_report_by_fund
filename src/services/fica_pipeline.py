from datasets.raw_fica import load_raw_fica
from transformers.fica_transformers import (
    filter_by_balance_type,
    select_relevant_columns,
    cast_columns_type,
    get_quantity_by_type,
    rename_and_order_fica_columns
)

def run_fica_pipeline(
        file_name: str ='Golf Holding FICA.xlsx',
        type_balance: int = 1
):

#--------------------------------------------------
# Load complete input data and transform to dataframe
#--------------------------------------------------

    df_temp = load_raw_fica(
        file_name=file_name,
    )

#--------------------------------------------------
# Apply FICA business transformations
#--------------------------------------------------

#--------------------------------------------------
# Keeping only relevant columns
#--------------------------------------------------

    df_temp = select_relevant_columns(
        raw_fica=df_temp)

#--------------------------------------------------
# Filtering by type
#--------------------------------------------------

    df_temp = filter_by_balance_type(
        fica=df_temp,
        type_balance=type_balance
    )

#--------------------------------------------------
# Cast columns types
#--------------------------------------------------

    df_temp = cast_columns_type(
        fica = df_temp)

#--------------------------------------------------
# Get Quantity by Asset
#--------------------------------------------------

    df_temp = get_quantity_by_type(
        fica= df_temp
    )

#--------------------------------------------------
# Prepare Final FICA Report
#--------------------------------------------------

    df_temp = rename_and_order_fica_columns(
        fica=df_temp
    )

    return df_temp