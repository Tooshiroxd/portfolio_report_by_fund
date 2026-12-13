import re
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

def _sanitize_sheet_name(
        name: str
) -> str:

    clean = re.sub(r'[\\/*?:\[\]]', '_', str(name)).strip()
    if not clean or clean.lower() == 'history':
        clean = f'Sheet_{clean}' if clean else 'Sheet1'
    return clean[:31]

def _sanitize_table_name(
        name:str
) -> str:

    clean = re.sub(r'[^a-zA-Z0-9_]','_', str(name)).strip('_')
    if not clean or clean[0].isdigit():
        clean= f'tbl_{clean}'
    return clean