# Day 15 - Python Basics

## Why Python for cloud?
- Bash is great for short commands; Python is better when logic grows.
- Used for automation, working with data/JSON, and calling APIs.
- AWS has an official Python library: **boto3**.

## Running Python
| Command | What it does |
|---|---|
| `python3` | Opens the interactive shell (`>>>`). Type `exit()` to leave |
| `python3 script.py` | Runs a Python file |

- `$` prompt = Bash (Linux commands)
- `>>>` prompt = Python (Python code)

## Data types
| Type | Example | Meaning |
|---|---|---|
| `str` | `"web-1"` | Text |
| `int` | `80` | Whole number |
| `float` | `4.99` | Decimal number |
| `bool` | `True` / `False` | Yes or no |

## f-strings
```python
name = "cloud"
print(f"I love {name}")
```

## Lists (ordered collection)
```python
ports = [22, 80, 443]
ports[0]          # 22 (counting starts at 0)
ports.append(3306)
len(ports)        # 4
```

## Dictionaries (key -> value)
```python
server = {"name": "web-1", "ip": "10.0.1.5"}
server["ip"]          # 10.0.1.5
server["status"] = "up"
```
Dictionaries look almost exactly like JSON, which every AWS API returns.

## if / elif / else
```python
if usage >= 90:
    print("CRITICAL")
elif usage >= 80:
    print("WARNING")
else:
    print("OK")
```
- End the line with `:`
- Indent the block with 4 spaces (indentation is part of the code)

## for loops
```python
for port in ports:
    print(port)

for i in range(3):    # 0, 1, 2
    print(i)
```

## Functions
```python
def check_disk(usage, limit=80):
    if usage >= limit:
        return "ALERT"
    return "OK"
```
`limit=80` is a default value (like `${1:-80}` in Bash).

## Bash vs Python
| Bash | Python |
|---|---|
| `echo "hi"` | `print("hi")` |
| `name="x"` then `$name` | `name = "x"` then `name` |
| `if [ $a -gt 5 ]; then ... fi` | `if a > 5:` + indented block |
| `for x in a b c; do ... done` | `for x in ["a", "b", "c"]:` |

## Hands-on
- `scripts/basics.py`: loops over a list of servers and prints a disk status (OK / WARNING / CRITICAL) using a function.
- Mini-challenge: added `app-1` with 79% disk -> result is OK (below the 80% warning limit).

## Common errors
| Error | Cause |
|---|---|
| `IndentationError` | Spaces don't line up, or tabs mixed with spaces |
| `SyntaxError` | Missing `:`, quote, or bracket |
| Bash error on Python code | Typed Python at the `$` prompt instead of `>>>` |
