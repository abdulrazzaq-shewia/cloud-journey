# Day 16 - Python Files and JSON

## Opening files
```python
with open("file.txt", "w") as f:
    f.write("hello\n")
```
`with` closes the file automatically.

| Mode | Meaning | Bash equivalent |
|---|---|---|
| `"r"` | read (default) | `cat` |
| `"w"` | write - erases the file first | `>` |
| `"a"` | append to the end | `>>` |

## Reading
```python
with open("file.txt") as f:
    for line in f:
        print(line.strip())
```

## JSON vs Python
| JSON | Python |
|---|---|
| object `{}` | dict |
| array `[]` | list |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

JSON requires double quotes.

## json module
| Function | Direction |
|---|---|
| `json.load(f)` | file -> Python |
| `json.dump(data, f, indent=2)` | Python -> file |
| `json.loads(text)` | string -> Python |
| `json.dumps(data)` | Python -> string |

The "s" means string.

## Error handling
```python
try:
    with open("missing.json") as f:
        data = json.load(f)
except FileNotFoundError:
    print("File not found!")
```

## Useful commands
- `python3 -m json.tool file.json` - validate and pretty-print JSON

## Hands-on
- `data/servers.json` - input list of servers
- `scripts/inventory.py` - reads the JSON, labels each server OK / WARNING / CRITICAL / STOPPED, writes `data/report.json` (overwrite) and appends to `data/inventory.log`

## Why it matters
AWS CLI and APIs return JSON. Python turns it into dicts and lists to loop over.
