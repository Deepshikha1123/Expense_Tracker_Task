#!/usr/bin/env python3
"""
CLI entrypoint. Validates inputs at the CLI boundary and rejects bad input early.
"""
import argparse
import sys
import os
from datetime import datetime
from logic import add_expense, list_expenses, total_by_category, summary

DB_PATH = os.path.join(os.path.dirname(__file__), 'expenses.json')


def parse_args():
    parser = argparse.ArgumentParser(description='Expenses CLI (JSON DB)')
    sub = parser.add_subparsers(dest='command')

    p_add = sub.add_parser('add', help='Add a new expense')
    p_add.add_argument('--amount', required=True, help='Amount as a positive number')
    p_add.add_argument('--category', required=True, help='Category name (e.g. food, transport)')
    p_add.add_argument('--description', default='', help='Optional short description')

    p_list = sub.add_parser('list', help='List expenses')
    p_list.add_argument('--category', help='Filter by category')

    p_summary = sub.add_parser('summary', help='Show total and breakdown by category')

    args = parser.parse_args()
    if not args.command:
        parser.error('command required (add, list, total)')
    return args


def validate_date(s):
    try:
        d = datetime.fromisoformat(s).date()
        return d.isoformat()
    except Exception:
        raise ValueError('Invalid date; expected YYYY-MM-DD')


def validate_amount(s):
    try:
        a = float(s)
    except Exception:
        raise ValueError('Invalid amount; expected a number')
    if a <= 0:
        raise ValueError('Amount must be positive')
    return a


def main():
    args = parse_args()
    try:
        if args.command == 'add':
            # auto-date today
            date_iso = datetime.today().date().isoformat()
            amount = validate_amount(args.amount)
            category = args.category.strip()
            if not category:
                raise ValueError('Category must be non-empty')
            description = args.description.strip()
            expense = {
                'date': date_iso,
                'amount': amount,
                'category': category,
                'description': description,
            }
            add_expense(DB_PATH, expense)
            print('Added expense:', expense)

        elif args.command == 'list':
            items = list_expenses(DB_PATH, category=args.category)
            if not items:
                print('No expenses found')
            else:
                # simple table: idx | date | amount | category | description
                header = ('idx', 'date', 'amount', 'category', 'description')
                rows = []
                for i, e in enumerate(items, 1):
                    rows.append((str(i), e.get('date', ''), f"{float(e.get('amount',0)):.2f}", e.get('category',''), e.get('description','')))
                table = [header] + rows
                cols = list(zip(*table))
                widths = [max(len(str(x)) for x in c) for c in cols]
                fmt = '  '.join('{:<%d}' % w for w in widths)
                print(fmt.format(*header))
                for r in rows:
                    print(fmt.format(*r))

        elif args.command == 'summary':
            total, by_cat = summary(DB_PATH)
            print('Total spending: {:.2f}'.format(total))
            if by_cat:
                print('\nBreakdown by category:')
                for cat, amt in sorted(by_cat.items(), key=lambda x: -x[1]):
                    print('  {:20s} {:10.2f}'.format(cat, amt))

    except ValueError as e:
        print('Error:', e, file=sys.stderr)
        sys.exit(2)
    except Exception as e:
        print('Unexpected error:', e, file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
