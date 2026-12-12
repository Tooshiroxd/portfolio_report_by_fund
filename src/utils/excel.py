import pandas as pd 
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.worksheet.worksheet import Worksheet

def df_to_worksheet(
        df: pd.DataFrame,
        wb: Workbook | None = None,
        sheet_name: str = 'Sheet1'
) -> Worksheet:

    if wb is None:
        wb = Workbook()
        ws = wb.active
        ws.title = sheet_name

    else:
        if sheet_name in wb.sheetnames:
            del wb[sheet_name]
        ws = wb.create_sheet(title=sheet_name)
                             
    for row in dataframe_to_rows(df, index= False, header= True):
        ws.append(row)

    return ws

def format_by_column_type(
        ws: Worksheet,
        column_formats: dict[str, str],        
) -> Worksheet:
    
    for col in ws.iter_cols():
        header = str(col[0].value)

        if header in column_formats:
            excel_format = column_formats[header]
            for cell in col[1:]:
                cell.number_format = excel_format

    return ws

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import (
    Font,
    PatternFill
)
from openpyxl.worksheet.table import (
    Table,
    TableStyleInfo
)

def excel_format(raw_file, sheet_name, cell, float_type_columns, table_name):

    wb = load_workbook(raw_file)
    ws = wb[sheet_name]

    ws.freeze_panes = cell


    #--------------------------------------------------
    # Setting Decimal
    #--------------------------------------------------

    float_type_columns = float_type_columns

    for col in ws.iter_cols():

        header = str(col[0].value)

        if header in float_type_columns:

            for cell in col[1:]:
                cell.number_format = '#,##0.0000; -#;#,##.0000;-' 

    #--------------------------------------------------
    # Set Columns Width
    #--------------------------------------------------

    for column in ws.columns:

        max_lenght = 0
        column_letter = get_column_letter(column[0].column)

        for cell in column:

            try:
                max_lenght = max(max_lenght, len(str(cell.value)))
            except:
                pass

        adjusted_width = min(max_lenght+2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width

    #--------------------------------------------------
    # Set Table Format
    #--------------------------------------------------

    tabla = Table(
        displayName= table_name,
        ref=f'A1:{get_column_letter(ws.max_column)}{ws.max_row}'
    )

    style = TableStyleInfo(
        name='TableStyleLight1',
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=False,
        showColumnStripes=False
    )

    tabla.tableStyleInfo = style

    ws.add_table(tabla)

    #--------------------------------------------------
    # Setting Institucional Colours
    #--------------------------------------------------

    header_fill = PatternFill(
        fill_type='solid',
        fgColor='F36A10'
    )

    header_font = Font(
        color= 'FFFFFF',
        bold= True
    )

    for col in range (1, ws.max_column + 1):
        ws.cell(row= 1, column= col).fill = header_fill
        ws.cell(row= 1, column= col).font = header_font

    wb.save(raw_file)