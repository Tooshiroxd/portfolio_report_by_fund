import sys
import pandas as pd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from services.fica_pipeline import run_fica_pipeline

def main():
    fica = run_fica_pipeline()
    return fica

if __name__ == "__main__":
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 1000)
    pd.set_option(
        "display.float_format",
        lambda x: f"{x:,.4f}".replace(",", "X").replace(".", ",").replace("X", "."),
    )
    df = main()
    print (df)