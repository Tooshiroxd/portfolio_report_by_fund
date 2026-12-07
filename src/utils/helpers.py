def normalize_headers (df):

    df.columns = (
        df.columns
        .str.replace('\n', ' ', regex= True)
        .str.replace('\r', ' ', regex= True)
        .str.replace('_', ' ', regex= True)
        .str.replace(r'\s+', ' ', regex= True)
        .str.strip()
        .str.upper()
        .str.replace(' ', '_', regex= True)
    )

    return df