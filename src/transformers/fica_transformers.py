def filter_by_balance_type(fica, type_balance):

    df_temp = fica[fica['TIPO_SALDO'] == type_balance]

    return df_temp