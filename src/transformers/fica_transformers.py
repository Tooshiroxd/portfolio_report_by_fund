import pandas as pd
import numpy as np 

#--------------------------------------------------
# Filtering by type
#--------------------------------------------------

def filter_by_balance_type(fica, type_balance):

    df_temp = fica[fica['TIPO_SALDO'] == type_balance]

    return df_temp

#--------------------------------------------------
# Selecting relevant columns
#--------------------------------------------------

def select_relevant_columns(raw_fica):
    
    raw_fica = raw_fica[[
        'FEC_VALORACION',
        'CARTERA_CODIGO',
        'GESTORA_NOMBRE_RESUMIDO',
        'CARTERA_NOMBRE_RESUMIDO',
        'INSTRUMENTO_CODIGO',
        'INSTRUMENTO_ALIAS',
        'INSTRUMENTO_CODIGO_ISIN',
        'COTIZACION',
        'TITULOS',
        'NOMINAL_DIV',
        'TIPO_SALDO',
        'INDICA_TV',
        'INDICA_CV',
        'INDICA_CLASE',
        'DESCRIPCION_CV'
    ]]

    return raw_fica

#--------------------------------------------------
# Cast columns types
#--------------------------------------------------

def cast_columns_type (fica):

    df_temp = fica

    df_temp['FEC_VALORACION'] = pd.to_datetime(df_temp['FEC_VALORACION'])

    df_temp = df_temp.astype(
        {
            'CARTERA_CODIGO' : 'Int64',
            'GESTORA_NOMBRE_RESUMIDO' : 'string',
            'CARTERA_NOMBRE_RESUMIDO' : 'string',
            'INSTRUMENTO_CODIGO' : 'Int64',
            'INSTRUMENTO_ALIAS' : 'string',
            'INSTRUMENTO_CODIGO_ISIN' : 'string',
            'COTIZACION' : 'float64',
            'TITULOS' : 'float64',
            'NOMINAL_DIV' : 'float64',
            'TIPO_SALDO' : 'Int64',
            'INDICA_TV' : 'string',
            'INDICA_CV' : 'string',
            'INDICA_CLASE' : 'string',
            'DESCRIPCION_CV' : 'string'
        }
    )

    return df_temp

def get_quantity_by_type(fica):

    condiciones = [
        (fica['INDICA_TV'] == 'RV') | 
        (fica['INDICA_TV'] == 'AM') & (fica['INDICA_CLASE'].isin(['DPL', 'DPC', 'EC'])),
        (fica['INDICA_TV'] == 'RF') | 
        (fica['INDICA_TV'] == 'AM') & (fica['INDICA_CLASE'].isin(['PDBC', 'PE'])),
    ]

    nominales = [
        fica['TITULOS'],
        fica['NOMINAL_DIV']
    ]

    df_temp = fica

    df_temp['QUANTITY'] = np.select(condiciones, nominales, default=np.nan)

    return df_temp

def rename_and_order_fica_columns(fica):

    column_mapping = {
        'FEC_VALORACION' : 'AS_DATE',
        'GESTORA_NOMBRE_RESUMIDO' : 'AGF',
        'CARTERA_NOMBRE_RESUMIDO' : 'FUND',
        'CARTERA_CODIGO' : 'FUND_CODE',
        'INSTRUMENTO_CODIGO' : 'ASSET_CODE',
        'INSTRUMENTO_ALIAS' : 'NEMO',
        'INSTRUMENTO_CODIGO_ISIN' : 'ISIN',
        'COTIZACION' : 'PRICE',
        'QUANTITY' : 'QUANTITY',
        'DESCRIPCION_CV' : 'DESCRIPTION_ASSET_TYPE'
    }

    df_temp = fica 

    df_final = df_temp[list(column_mapping.keys())].copy()

    df_final = df_final.rename(columns=column_mapping)

    return df_final