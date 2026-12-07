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