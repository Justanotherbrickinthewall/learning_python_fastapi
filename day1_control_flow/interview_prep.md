# Day 1 — Interview Prep: Python Core Concepts

> **Goal:** Prepare for interview questions on Python fundamentals, control flow, data structures, and file handling.

---

## 📋 Conceptual Questions

### 1. Control Flow & Truthiness

**Q: What is "truthiness" in Python? Give examples of values that are falsy.**

**Answer Notes:**

- Python evaluates conditions by checking if an object is "truthy" or "falsy"
- Falsy values: `None`, `False`, `0`, `0.0`, `''`, `[]`, `{}`, `set()`
- Everything else is truthy (including non-empty strings, lists, etc.)

**Example:**

```python
if []:  # False - empty list is falsy
    print("Empty")
else:
    print("Not empty")  # This prints
```

---

### 2. Lists vs Tuples

**Q: When would you use a tuple instead of a list? What makes tuples hashable?**

**Answer Notes:**

- Tuples are immutable → can't modify after creation
- Use tuples for: fixed-size data, dictionary keys, function return values with multiple items
- Tuples are hashable (if all elements are hashable) → can be dict keys
- Lists are mutable → use for dynamic collections that need modification

**Backend Relevance:**

- Use tuples for cache keys: `cache[(user_id, date)]`
- Use lists for accumulating records before bulk DB inserts

---

### 3. Mutability & References

**Q: Explain why modifying a list through one variable affects another. What's the difference between `is` and `==`?**

**Answer Notes:**

- Variables are references to objects, not the objects themselves
- `a = [1, 2]`, `b = a` → both point to same object
- `is` checks identity (same memory address)
- `==` checks equality (same value)

**Example:**

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)  # [1, 2, 3, 4] - same object modified
print(a is b)  # True
print(a == b)  # True
```

---

### 4. Default Arguments Trap

**Q: What's wrong with this function? How would you fix it?**

```python
def append_item(item, lst=[]):
    lst.append(item)
    return lst
```

**Answer Notes:**

- Mutable default arguments are created once and reused across calls
- This causes shared state between function calls
- Fix: Use `None` as default and create new list inside function

**Correct Version:**

```python
def append_item(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst
```

---

### 5. Comprehensions vs Loops

**Q: When should you use list comprehensions vs regular for loops?**

**Answer Notes:**

- Comprehensions: more Pythonic, often faster (C-level implementation), concise
- Use loops when: you need complex logic, multiple statements, or side effects
- Comprehensions are great for transformations and filtering

**Example:**

```python
# Comprehension - concise and fast
squares = [x**2 for x in range(10) if x % 2 == 0]

# Loop - needed for complex logic
results = []
for x in range(10):
    if x % 2 == 0:
        square = x**2
        results.append(square)
        log_transform(square)  # Side effect
```

---

### 6. Dictionary Operations

**Q: What's the difference between `dict.get(key)` and `dict[key]`? When would you use `defaultdict`?**

**Answer Notes:**

- `dict[key]` raises `KeyError` if key doesn't exist
- `dict.get(key, default)` returns `None` (or default) if key missing
- `defaultdict(factory)` automatically creates missing keys using factory function

**Use Cases:**

- `dict.get()`: when key might not exist and you want a default
- `defaultdict`: when grouping/accumulating data (e.g., `defaultdict(list)`)

---

### 7. File Handling Best Practices

**Q: Why should you use `with` statement for file operations?**

**Answer Notes:**

- `with` ensures file is closed even if exception occurs
- Implements context manager protocol (`__enter__`, `__exit__`)
- Prevents resource leaks
- More Pythonic than manual `open()`/`close()`

**Example:**

```python
# Good
with open("file.txt") as f:
    content = f.read()

# Bad - file might not close on exception
f = open("file.txt")
content = f.read()
f.close()
```

---

## 💻 Coding Challenges

### Challenge 1: Word Frequency Counter

**Problem:**
Write a function that takes a list of words and returns a dictionary mapping each word to its frequency. Use the most Pythonic approach.

**Requirements:**

- Handle empty list
- Case-insensitive counting
- Return sorted by frequency (descending)

**Solution Template:**

```python
def word_frequency(words):
    # Your code here
    pass

# Test
words = ["apple", "banana", "Apple", "cherry", "banana"]
result = word_frequency(words)
# Expected: {"apple": 2, "banana": 2, "cherry": 1}
```

**Hints:**

- Use `Counter` from `collections`
- Normalize case with `.lower()`

---

### Challenge 2: Group by Department

**Problem:**
Given a list of tuples `(name, department)`, group employees by department. Return a dictionary where keys are departments and values are lists of employee names.

**Requirements:**

- Handle empty input
- Preserve order of first appearance
- Use efficient data structure

**Solution Template:**

```python
def group_by_department(employees):
    # Your code here
    pass

# Test
employees = [
    ("Alice", "Engineering"),
    ("Bob", "Design"),
    ("Charlie", "Engineering"),
]
result = group_by_department(employees)
# Expected: {"Engineering": ["Alice", "Charlie"], "Design": ["Bob"]}
```

**Hints:**

- Consider `defaultdict(list)` or `dict.setdefault()`

---

### Challenge 3: Filter and Transform

**Problem:**
Write a function that takes a list of numbers and returns a list of squares of even numbers, using a list comprehension.

**Requirements:**

- One-liner comprehension
- Only include even numbers
- Handle empty list

**Solution Template:**

```python
def even_squares(numbers):
    # Your code here (one line)
    pass

# Test
numbers = [1, 2, 3, 4, 5, 6]
result = even_squares(numbers)
# Expected: [4, 16, 36]
```

---

### Challenge 4: CSV Parser

**Problem:**
Write a function that reads a CSV file and calculates the average age per city. Return a dictionary mapping city → average age.

**Requirements:**

- Use `csv` module (not pandas)
- Handle missing or invalid age values gracefully
- Round averages to 2 decimal places

**Solution Template:**

```python
import csv

def average_age_by_city(csv_file):
    # Your code here
    pass

# Test (assume people.csv exists)
result = average_age_by_city("people.csv")
# Expected: {"New York": 25.0, "Boston": 29.0, "Chicago": 35.0}
```

**Hints:**

- Use `csv.DictReader` for easier column access
- Handle `ValueError` when converting age to int

---

### Challenge 5: Deduplication with Order Preservation

**Problem:**
Write a function that removes duplicates from a list while preserving the original order of first occurrence.

**Requirements:**

- Preserve order
- Handle various data types
- Efficient solution (O(n) time)

**Solution Template:**

```python
def deduplicate(lst):
    # Your code here
    pass

# Test
items = ["apple", "banana", "apple", "cherry", "banana"]
result = deduplicate(items)
# Expected: ["apple", "banana", "cherry"]
```

**Hints:**

- Use `dict.fromkeys()` (Python 3.7+ preserves insertion order)
- Or use a `set` to track seen items

---

## 🎯 Interview Tips

1. **Explain your approach first** - Don't jump straight to code
2. **Think about edge cases** - Empty lists, None values, type errors
3. **Optimize when asked** - Mention time/space complexity
4. **Use Pythonic idioms** - Show you know the language well
5. **Ask clarifying questions** - About requirements, constraints, edge cases

---

## 📝 Self-Assessment Checklist

Before moving to Day 2, ensure you can:

- [ ] Explain Python's truthiness model
- [ ] Differentiate between mutable and immutable types
- [ ] Identify and fix the mutable default argument trap
- [ ] Write clean list/dict comprehensions
- [ ] Use `Counter` and `defaultdict` appropriately
- [ ] Handle file I/O with context managers
- [ ] Solve coding problems using Pythonic patterns

---

**Next Steps:** Review your practice solutions from `runner.py` and compare with interview prep answers. Identify any gaps before moving to Day 2.
