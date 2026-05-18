"""
Logic layer: expense operations built on top of `storage`.
Plain functions and dicts, no classes.
"""
from typing import List, Dict, Tuple
import storage


def add_expense(path: str, expense: Dict) -> None:
    db = storage.load_db(path)
    db.append(expense)
    storage.save_db(path, db)


def list_expenses(path: str, category: str = None) -> List[Dict]:
    db = storage.load_db(path)
    if category:
        return [e for e in db if e.get('category') == category]
    return db


def total_by_category(path: str, category: str = None) -> float:
    items = list_expenses(path, category=category)
    total = 0.0
    for e in items:
        try:
            total += float(e.get('amount', 0))
        except (TypeError, ValueError):
            continue
    return total


def summary(path: str) -> Tuple[float, Dict[str, float]]:
    db = storage.load_db(path)
    total = 0.0
    by_cat = {}
    for e in db:
        try:
            amt = float(e.get('amount', 0))
        except (TypeError, ValueError):
            continue
        total += amt
        cat = e.get('category') or 'uncategorized'
        by_cat[cat] = by_cat.get(cat, 0.0) + amt
    return total, by_cat
