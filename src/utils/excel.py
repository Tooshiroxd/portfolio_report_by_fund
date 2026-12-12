import pandas as pd 

from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.styles import(
    Font,
    PatternFill
)
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.worksheet.table import (
    Table,
    TableStyleInfo
)

from src.utils.helpers import (
    _sanitize_sheet_name,
    _sanitize_table_name
)

def df_to_worksheet(
        df: pd.DataFrame,
        wb: Workbook | None = None,
        sheet_name: str = 'Sheet1'
) -> Worksheet:

    sheet_name = _sanitize_sheet_name(sheet_name)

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

def apply_table_format(
        ws: Worksheet,
        table_name: str,
        style_name: str = 'TableStyleLight1'
) -> Worksheet:

    if ws.max_row < 2:
        return ws

    safe_table_name = _sanitize_table_name(table_name)

    new_table = Table(
        displayName=safe_table_name,
        ref= f'A1:{get_column_letter(ws.max_column)}{ws.max_row}'
    )

    style = TableStyleInfo(
        name=style_name,
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=False,
        showColumnStripes=False
    )

    new_table.tableStyleInfo = style
    ws.add_table(new_table)

    return ws

def style_header(
        ws: Worksheet,
        fill_color: str | None = None,
        font_color: str | None = None,
) -> Worksheet:

    header_fill = PatternFill(
        fill_type='solid', 
        fgColor= fill_color
        ) if fill_color else None
    header_font = Font(
        color= font_color,
        bold= True
    ) if font_color else Font(bold=True)

    for col in range (1, ws.max_column + 1):
        cell = ws.cell(row=1, column= col)
        cell.fill = header_fill
        cell.font = header_font

    return ws

def adjusted_cols_width(
        ws: Worksheet,
        min_width: int = 12,
        max_width: int = 50,
        padding: int = 6
) -> Worksheet:

    for column in ws.columns:

        max_lenght = 0
        column_letter = get_column_letter(column[0].column)

        for cell in column:
                if cell.value is not None:
                    max_lenght = max(max_lenght, len(str(cell.value)))

        width = max(min_width, min(max_lenght + padding, max_width))
        ws.column_dimensions[column_letter].width = width

    return ws 

def freeze_panes(
    ws: Worksheet,
    cell: str,
) -> Worksheet:
    
    ws.freeze_panes = cell

    return ws

def format_worksheet(
    ws: Worksheet,
    column_formats: dict[str, str] | None = None,
    table_name: str | None = None,
    header_fill_color: str | None = None,
    header_font_color: str | None = None,
    autofit_cols: bool = False,
    max_col_width: int = 50,
    col_padding: int = 4,
    freeze_cell: str | None = None,
) -> Worksheet:
    
    if column_formats:
        ws = format_by_column_type(
            ws=ws, 
            column_formats=column_formats
            )

    if table_name:
        ws = apply_table_format(
            ws=ws, 
            table_name=table_name
            )

    if header_fill_color or header_font_color:
        ws = style_header(
            ws=ws,
            fill_color=header_fill_color,
            font_color=header_font_color,
        )

    if autofit_cols:
        ws = adjusted_cols_width(
            ws=ws,
            max_width=max_col_width,
            padding=col_padding,
        )

    if freeze_cell:
        ws = freeze_panes(
            ws=ws,
            cell=freeze_cell)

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