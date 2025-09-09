from pathlib import Path
import uuid

def get_root_path():
    """
    Возвращает корневой каталог проекта: LMS
    """
    return Path(__file__).parent.parent.parent.parent.parent

def is_valid_uuid(val):
    try:
        uuid.UUID(str(val))
        return True
    except ValueError:
        return False
