import os
from config.paths import OUTPUT_FOLDER

def export_to_excel(df, name):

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

