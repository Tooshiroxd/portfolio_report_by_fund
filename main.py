import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from services.fica_pipeline import run_fica_pipeline

def main():
    fica = run_fica_pipeline()
    return fica

if __name__ == "__main__":
    df = main()
    print (df)