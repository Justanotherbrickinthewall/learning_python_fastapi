
# 🧠 Day 1 — Python Core Refresher (Deep Dive Notes)

> **Goal:** Build a foundational understanding of Python’s syntax, data model, mutability, and file handling.
> These are the building blocks before moving into async, OOP, and FastAPI.

---

## 🧩 1. Core Control Flow

### 🔹 `if` / `elif` / `else`
- Python evaluates conditions by **truthiness**, not just Boolean `True`/`False`.
- Objects are “truthy” unless:
  - They are `None`, `False`, `0`, `0.0`, empty (`''`, `[]`, `{}`, `set()`).

```python
x = 5
if x > 10:
    print("Greater")
elif x == 10:
    print("Equal")
else:
    print("Smaller")
````

✅ Internally:

1. Evaluates `bool(expression)`
2. Executes the first block that returns `True`.

---

### 🔹 Loops

#### For Loop

Python’s `for` loop iterates over **iterables** (not indexes).

```python
for fruit in ["apple", "banana", "cherry"]:
    print(fruit)
```

Internally:

```python
_it = iter(sequence)
while True:
    try:
        value = next(_it)
    except StopIteration:
        break
```

#### While Loop

Repeats while a condition remains true.

```python
n = 0
while n < 3:
    print(n)
    n += 1
```

#### Control Keywords

| Keyword    | Effect                   |
| ---------- | ------------------------ |
| `break`    | Exit the nearest loop    |
| `continue` | Skip current iteration   |
| `pass`     | Do nothing (placeholder) |

---

### 🔹 `range()` and `enumerate()`

#### `range()`

Efficient, lazy integer sequence.

```python
for i in range(0, 10, 2):
    print(i)
```

* Does **not** store all numbers in memory.
* Stores only `(start, stop, step)`.

#### `enumerate()`

Used to loop with indexes.

```python
for i, name in enumerate(['A', 'B', 'C'], start=1):
    print(i, name)
```

---

## 🧩 2. Python Data Types

### 🔹 Primitives

| Type    | Mutable | Example    |
| ------- | ------- | ---------- |
| `int`   | ❌       | 5          |
| `float` | ❌       | 3.14       |
| `str`   | ❌       | "hello"    |
| `bool`  | ❌       | True/False |

✅ All stored as **objects** on the heap.
Small integers (–5 → 256) and short ASCII strings are *interned* for reuse.

---

### 🔹 Collections

| Type    | Mutable | Ordered  | Example     |
| ------- | ------- | -------- | ----------- |
| `list`  | ✅       | ✅        | `[1, 2, 3]` |
| `tuple` | ❌       | ✅        | `(1, 2, 3)` |
| `set`   | ✅       | ❌        | `{1, 2, 3}` |
| `dict`  | ✅       | ✅ (3.7+) | `{'a': 1}`  |

---

### 🔹 List

Dynamic arrays with overallocated memory.

```python
nums = [1, 2, 3]
nums.append(4)
nums[0] = 99
```

⚠️ **Pitfall:** shallow vs deep copy

```python
a = [[1,2],[3,4]]
b = a.copy()
a[0][0] = 999
print(b)  # [[999,2],[3,4]]
```

---

### 🔹 Tuple

Immutable sequences.

```python
p = (10, 20)
```

✅ Fast, hashable, safe for keys.

---

### 🔹 Set

Unique unordered elements, implemented as hash tables.

```python
s = {1, 2, 3}
s.add(4)
print(3 in s)
```

---

### 🔹 Dict

Key-value mappings using open addressing (hash-based).

```python
user = {"name": "Shekhar", "role": "Engineer"}
user["age"] = 30
```

---

## 🧩 3. Advanced Containers (`collections`)

### 🔹 `defaultdict`

Automatically initializes missing keys.

```python
from collections import defaultdict
groups = defaultdict(list)
groups['a'].append(1)
print(groups)  # {'a': [1]}
```

Internally overrides `__missing__`.

---

### 🔹 `Counter`

Counts hashable items.

```python
from collections import Counter
fruits = ["apple", "banana", "apple"]
print(Counter(fruits))  # Counter({'apple': 2, 'banana': 1})
```

Supports addition/subtraction and `.most_common()`.

---

### 🔹 `OrderedDict`

Preserves insertion order (pre–3.7 necessity).

```python
from collections import OrderedDict
od = OrderedDict()
od["x"] = 1
od["y"] = 2
```

---

### 🔹 `namedtuple`

Immutable record-like tuples.

```python
from collections import namedtuple
Point = namedtuple("Point", ["x", "y"])
p = Point(10, 20)
print(p.x, p.y)
```

✅ Light, memory-efficient alternative to classes.
Supports `. _asdict()`, `._replace()`, `._fields`.

---

## 🧩 4. Functions & Scope

### 🔹 Defining Functions

```python
def greet(name="World"):
    return f"Hello, {name}!"
```

---

### 🔹 `*args` and `**kwargs`

* `*args`: extra positional args → tuple
* `**kwargs`: extra keyword args → dict

```python
def demo(a, *args, **kwargs):
    print(a)
    print(args)
    print(kwargs)

demo(1, 2, 3, x=10, y=20)
# a=1, args=(2,3), kwargs={'x':10,'y':20}
```

---

### 🔹 Mutable Default Argument Trap

```python
def bad(x, lst=[]):  # BAD ❌
    lst.append(x)
    return lst
```

✅ Fix:

```python
def good(x, lst=None):
    if lst is None:
        lst = []
    lst.append(x)
    return lst
```

---

### 🔹 Scope (LEGB Rule)

Python looks up variables in this order:

1. **L**ocal
2. **E**nclosing
3. **G**lobal
4. **B**uiltins

```python
x = "global"
def outer():
    x = "enclosing"
    def inner():
        print(x)  # enclosing
    inner()
```

`nonlocal` lets you modify enclosing variables.

---

## 🧩 5. Mutability & Identity

* Every variable is a reference to a heap object.
* `id(obj)` → memory address (identity).
* `is` → same object; `==` → same value.

```python
a = [1, 2]
b = a
a.append(3)
print(b)  # [1, 2, 3]
```

✅ Immutable → new object created:

```python
x = 10
print(id(x))
x += 1
print(id(x))  # different
```

---

## 🧩 6. Comprehensions

### 🔹 List Comprehension

```python
squares = [n**2 for n in range(5)]
```

With conditions:

```python
evens = [n for n in range(10) if n % 2 == 0]
```

Nested:

```python
matrix = [[1,2],[3,4]]
flat = [x for row in matrix for x in row]
```

---

### 🔹 Dict Comprehension

```python
squares = {x: x**2 for x in range(5)}
```

---

### 🔹 Set Comprehension

```python
unique = {char for char in "banana"}
```

---

### 🔹 Generator Comprehension

```python
gen = (x**2 for x in range(10))
next(gen)
```

✅ Lazy, memory-efficient (used in streaming pipelines).

---

## 🧩 7. File Handling

### 🔹 Open / Read / Write

```python
with open("demo.txt", "w", encoding="utf-8") as f:
    f.write("Hello\nWorld")

with open("demo.txt") as f:
    for line in f:
        print(line.strip())
```

✅ `with` ensures `f.close()` even on errors.

---

### 🔹 Modes

| Mode   | Description       |
| ------ | ----------------- |
| `'r'`  | read              |
| `'w'`  | write (overwrite) |
| `'a'`  | append            |
| `'r+'` | read/write        |
| `'b'`  | binary mode       |

---

### 🔹 CSV Example

```python
import csv
with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age"])
    writer.writerow(["Shekhar", 30])

with open("data.csv") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
```

---

### 🔹 JSON Example

```python
import json
data = {"name": "Shekhar", "skills": ["Python", "FastAPI"]}

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

with open("data.json") as f:
    obj = json.load(f)
```

---

## 🧩 8. Python Internals — Quick Notes

* **Everything is an object.** Variables store *references*.
* **Reference counting** + **garbage collection** manage memory.
* **Small integers (-5 → 256)** and strings are **interned**.
* **Lists** use **dynamic over-allocation**.
* **Dicts/Sets** use **open addressing** for O(1) lookup.
* **Tuples** are immutable sequences (C-level contiguous memory).
* **Comprehensions** execute in their own local scope since Python 3.

---

# ✅ Summary

| Concept              | Key Insight                              |
| -------------------- | ---------------------------------------- |
| `if`, `for`, `while` | Truthiness + iterator protocol           |
| Data Types           | All objects; mutability defines behavior |
| Advanced Containers  | Extend dicts for convenience             |
| Functions            | Pass-by-object-reference                 |
| Mutability           | Shared references cause side effects     |
| Comprehensions       | C-level loops for clarity + speed        |
| File Handling        | Use `with` + encoding awareness          |

---

