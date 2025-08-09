# SAIL to CGEN - JSON to S-expression Converter

This project converts structured JSON data into S-expression (symbolic expression) format, commonly used in LISP and Scheme programming languages.

## Features

- **JSON Input**: Reads structured data from JSON files
- **S-expression Output**: Converts to LISP/Scheme-compatible S-expressions
- **Comprehensive Type Support**: Handles nested objects, arrays, strings, numbers, booleans, and null values
- **Date Recognition**: Automatically converts ISO date strings to `(make-date)` expressions
- **Symbol Handling**: Converts part numbers and identifiers to quoted symbols

## Transformation Rules

### Data Type Mapping

| JSON Type | S-expression Output | Example |
|-----------|-------------------|---------|
| Object | `(prefix:key ...)` | `(json:customer ...)` |
| Array | `(prefix:key (prefix:item ...) ...)` | `(json:items (json:item ...) ...)` |
| String | `"string"` | `"Dorothy"` |
| Number | `number` | `1.47` |
| Boolean | `true`/`false` | `true` |
| null | `nil` | `nil` |
| Date string (YYYY-MM-DD) | `(make-date YYYY MM DD)` | `(make-date 2012 08 06)` |
| Part numbers | `'symbol` | `'A4786` |

### Schema Conventions

- **Namespace Prefix**: All keys are prefixed with `json:` to create namespaced symbols
- **Array Item Naming**: For consistency and robustness, all elements within an array are given the generic key `json:item`
- **Nested Structure**: Maintains hierarchical structure from JSON
- **Quote Escaping**: Properly escapes quotes in string values

## Usage

### Basic Usage
```bash
python json_to_sexpr.py
```
This reads from `input.json` by default.

### Custom Input File
```bash
python json_to_sexpr.py my_data.json
```

### Example Input (input.json)
```json
{
  "receipt": "Oz-Ware Purchase Invoice",
  "date": "2012-08-06",
  "customer": {
    "first_name": "Dorothy",
    "family_name": "Gale"
  },
  "items": [
    {
      "part_no": "A4786",
      "descrip": "Water Bucket (Filled)",
      "price": 1.47,
      "quantity": 4
    }
  ],
  "shipped": true,
  "notes": null
}
```

### Example Output
```scheme
((json:receipt "Oz-Ware Purchase Invoice")
 (json:date (make-date 2012 08 06))
 (json:customer (json:first_name "Dorothy") (json:family_name "Gale"))
 (json:items (json:item (json:part_no 'A4786) (json:descrip "Water Bucket (Filled)") (json:price 1.47) (json:quantity 4)))
 (json:shipped true)
 (json:notes nil))
```

## Files

- `json_to_sexpr.py`: Main converter script
- `input.json`: Sample input file based on the YAML invoice example
- `README.md`: This documentation

## Requirements

- Python 3.6+
- Standard library only (no external dependencies)

## Error Handling

The script includes error handling for:
- Missing input files
- Invalid JSON syntax
- Malformed date strings (falls back to regular string handling)

## Testing

The included `input.json` file provides comprehensive test coverage for:
- Nested objects and arrays
- All JSON primitive types
- Date string parsing
- Special characters and escaping
- Boolean and null values
