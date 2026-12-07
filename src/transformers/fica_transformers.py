import pandas as pd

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
        'INSTRUMENTO_CODIGO',
        'INSTRUMENTO_ALIAS',
        'INSTRUMENTO_CODIGO_ISIN',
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
            'INSTRUMENTO_CODIGO' : 'Int64',
            'INSTRUMENTO_ALIAS' : 'string',
            'INSTRUMENTO_CODIGO_ISIN' : 'string',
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