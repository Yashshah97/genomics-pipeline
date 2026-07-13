import os
import tempfile
from typing import Optional

def create_temp_file(suffix: str = '', prefix: str = 'temp', directory: Optional[str] = None) -> str:
    """
    Creates a temporary file.

    Args:
        suffix (str): The suffix of the temporary file.
        prefix (str): The prefix of the temporary file.
        directory (Optional[str]): The directory where to create the temporary file. Defaults to None.

    Returns:
        str: The path to the created temporary file.
    """
    return tempfile.mkstemp(suffix=suffix, prefix=prefix, dir=directory)[1]

def get_temp_dir() -> str:
    """
    Gets a temporary directory.

    Returns:
        str: A temporary directory.
    """
    return tempfile.gettempdir()

def ensure_dir(path: str) -> None:
    """
    Ensures the existence of a directory.

    Args:
        path (str): The path to the directory.
    """
    os.makedirs(path, exist_ok=True)

def get_file_size(file_path: str) -> int:
    """
    Gets the size of a file in bytes.

    Args:
        file_path (str): The path to the file.

    Returns:
        int: The size of the file in bytes.
    """
    return os.path.getsize(file_path)
