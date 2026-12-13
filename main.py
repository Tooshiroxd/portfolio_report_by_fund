import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from src.services.fica_pipeline import generate_fica_report

def main():
    fica = generate_fica_report(
        input_file='Golf Holding FICA.xlsx',
        output_file='Reporte FICA.xlsx',
        type_balance=1 
    )
    return fica

if __name__ == "__main__":
    success = main()
    print(f"Proceso finalizado. Éxito: {success}")
