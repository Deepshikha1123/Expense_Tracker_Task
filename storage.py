"""
Storage layer: JSON read/write for expenses database.
Only uses standard library: json, os.
"""
import json
import os


def load_db(path):
    """Load the expenses list from `path`.

    - If file missing: create empty list file and return []
    - If file contains invalid JSON: raise ValueError
    - If top-level structure is not a list: raise ValueError
    """
    if not os.path.exists(path):
        save_db(path, [])
        return []
    with open(path, 'r', encoding='utf-8') as f:
        try:
            data = json.load(f)
        except (json.JSONDecodeError, UnicodeDecodeError):
            raise ValueError('Database file is corrupted JSON')
    if not isinstance(data, list):
        raise ValueError('Database file has invalid structure (expected list)')
    return data


def save_db(path, data):
    dirpath = os.path.dirname(path)
    if dirpath and not os.path.exists(dirpath):
        os.makedirs(dirpath, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
