import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

base_path = Path(os.getenv('BASE_DIR'))
INPUT_PATH = base_path / 'data' / 'input'
OUTPUT_PATH = base_path / 'data' / 'output'