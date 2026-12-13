import os
from config.paths import OUTPUT_FOLDER

def export_to_excel1(df, name):

    output_file = os.path.join(OUTPUT_FOLDER, name)

    try: 
        df.to_excel(
            output_file,
            index=False
        )

        print(f'💾 Se ha exportado el archivo {name} exitosamente')
        return True

    except PermissionError:
        print(f'🚨 No se ha podido guardar {name}')
        print('Verifique que el archivo no se encuentre abierto\n')
        return False

    except FileNotFoundError:
        print(f'🚨 No se ha encontrado: \n {OUTPUT_FOLDER}')
        print(f'Verifique su conexión y/o permisos de escritura.\n')
        return False

    except Exception as e:
        print(f'🚨 Error al exportar {name}: \n {e}')
        return False

from pathlib import Path
from openpyxl import Workbook
from config.paths import OUTPUT_FOLDER


def export_to_excel(
    wb: Workbook,
    name: str,
    output_dir: str | Path = OUTPUT_FOLDER,
) -> bool:
    """Guarda un Workbook de openpyxl en disco de forma segura."""
    file_name = name if name.endswith(".xlsx") else f"{name}.xlsx"
    output_path = Path(output_dir) / file_name

    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        wb.save(output_path)

        print(f"💾 Se ha exportado el archivo {file_name} exitosamente")
        return True

    except PermissionError:
        print(f"🚨 No se ha podido guardar {file_name}")
        print("Verifique que el archivo no se encuentre abierto\n")
        return False

    except FileNotFoundError:
        print(f"🚨 No se ha encontrado:\n {output_path.parent}")
        print("Verifique su conexión y/o permisos de escritura.\n")
        return False

    except Exception as e:
        print(f"🚨 Error al exportar {file_name}:\n {e}")
        return False
