import os
import tempfile
from pathlib import Path


SOURCE_DIR = Path(__file__).resolve().parent


def work_directory():
    configured = os.environ.get('EVORIA_WOLF_WORK_DIR')
    directory = Path(configured).expanduser() if configured else Path(tempfile.gettempdir()) / 'evoria-gray-wolf'
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def contact_data(filename):
    generated = work_directory() / filename
    return generated if generated.is_file() else SOURCE_DIR / 'validation' / filename
