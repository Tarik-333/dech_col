import sys
from pathlib import Path


NIVEAU2_DIR = Path(__file__).resolve().parents[1]

if str(NIVEAU2_DIR) not in sys.path:
    sys.path.insert(0, str(NIVEAU2_DIR))
