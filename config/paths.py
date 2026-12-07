import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

base_path = Path(os.getenv('BASE_DIR'))
INPUT_FOLDER = base_path / 'data' / 'input'
OUTPUT_FOLDER = base_path / 'data' / 'output'