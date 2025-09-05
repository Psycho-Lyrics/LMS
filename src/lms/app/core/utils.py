from pathlib import Path

def get_root_path():
    """
    Возвращает корневой каталог проекта: LMS
    """
    return Path(__file__).parent.parent.parent.parent.parent