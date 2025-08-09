# SAIL to CGEN - JSON to S-expression Converter
# Usage: Place your input JSON in 'input.json' and run this script.
import json
import sys
from datetime import datetime

def make_s_expr(key, value, prefix='json'):
    """
    Recursively convert JSON data to S-expression.
    """
    if isinstance(value, dict):
        items = []
        for k, v in value.items():
            items.append(make_s_expr(k, v, prefix))
        return f'({prefix}:{key} ' + ' '.join(items) + ')'
    elif isinstance(value, list):
        items = []
        for v in value:
            # Always use 'item' for elements in a list - more robust and consistent
            item_key = 'item'
            items.append(make_s_expr(item_key, v, prefix))
        return f'({prefix}:{key} ' + ' '.join(items) + ')'
    elif isinstance(value, str):
        # Try to parse date
        try:
            dt = datetime.strptime(value, '%Y-%m-%d')
            return f'({prefix}:{key} (make-date {dt.year} {dt.month:02d} {dt.day:02d}))'
        except Exception:
            # Escape quotes in strings and handle part numbers as symbols
            if key == 'part_no':
                return f"({prefix}:{key} '{value})"
            else:
                escaped_value = value.replace('"', '\\"')
                return f'({prefix}:{key} "{escaped_value}")'
    elif isinstance(value, bool):  # Check bool before int/float since bool is subclass of int
        bool_val = 'true' if value else 'false'
        return f'({prefix}:{key} {bool_val})'
    elif isinstance(value, (int, float)):
        return f'({prefix}:{key} {value})'
    elif value is None:
        return f'({prefix}:{key} nil)'
    else:
        return f'"{value}"'

def main():
    # Read input JSON
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = 'input.json'
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in '{input_file}': {e}")
        sys.exit(1)
    
    # Convert to S-expressions
    s_exprs = []
    for k, v in data.items():
        s_exprs.append(make_s_expr(k, v))
    
    # Format output with proper indentation
    result = '(' + '\n '.join(s_exprs) + ')'
    print(result)

if __name__ == '__main__':
    main()
