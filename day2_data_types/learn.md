
---

# 🧩 **DAY 2 — Python Data Types & Data Structures (Deep Dive Edition)**

---

## 🧠 Why This Day Matters

At senior interviews, Python data structure questions are **not** about syntax — they’re about:

* **Internal mechanics** (hash tables, memory model, copy vs reference)
* **Behavioral nuances** (mutability, identity, equality)
* **Performance trade-offs** (O(1) vs O(n))
* **Safety in concurrent/backend contexts** (immutability, caching, serialization)

If you can talk about *why* a list append is amortized O(1), or *why* using a mutable default in a dataclass is dangerous in a FastAPI app — you sound *principal-level immediately*.

---

## ⚙️ SECTION 1 — The Python Object Model

Everything in Python — numbers, strings, functions, modules — is an **object**.
Each object has:

1. **Identity** → `id(obj)` (its memory address)
2. **Type** → what kind of object it is (`type(obj)`)
3. **Value** → the data it holds

When you do:

```python
x = [1, 2, 3]
y = x
```

You have **two names pointing to the same object**.
No copy happens. This is why:

```python
y.append(4)
print(x)  # [1, 2, 3, 4]
```

Mutating through one reference affects the other.

✅ **Interview tip:** always mention *“names bind to objects, not objects to names.”*
That’s the Pythonic truth behind variable assignment.

---

## 🧩 SECTION 2 — Mutability and Immutability

| Type                                                 | Mutable? | Example                         |
| ---------------------------------------------------- | -------- | ------------------------------- |
| `list`, `dict`, `set`, `bytearray`                   | ✅        | can change contents in-place    |
| `int`, `float`, `str`, `tuple`, `frozenset`, `bytes` | ❌        | every change creates new object |

### 🔬 Why it matters

* Mutable objects **can’t be hashed** → can’t be used as dict keys.
* Mutable defaults in function args persist across calls.
* Immutability gives **thread safety**, crucial for async servers (FastAPI, Celery).

### 🧠 Analogy

Think of immutable objects as *Git commits*: every change produces a new snapshot; mutable ones are like *shared Google Docs* — changes reflect instantly for everyone with access.

---

## 🔹 SECTION 3 — Lists (Dynamic Arrays)

### 🔧 Internal design

* Backed by a **C array of PyObject*** pointers.
* Python **over-allocates** memory (by ~⅛) to reduce reallocations on `append()`.
* `append()` → amortized O(1); `insert(0, x)` → O(n).

### 🧪 Behavior

```python
nums = [1, 2, 3]
nums.append(4)        # mutate in place
nums += [5, 6]        # extend, also in place
nums = nums + [7, 8]  # creates a new list!
```

That last line reallocates — subtle but performance-critical when handling large lists in data pipelines.

### 💼 Backend use

* Batch accumulating records before bulk DB inserts.
* Queue-like buffers in API aggregation tasks.
* Be mindful: lists shared between requests (globals, defaults) cause data leakage.

---

## 🔹 SECTION 4 — Tuples (Immutable Sequences)

### 📘 Internals

* Fixed-size arrays of object references.
* Once built, structure and contents can’t change.

Why they exist:

* They’re **hashable** (if contents are).
* Faster than lists (no resizing overhead).
* Perfect as **dict keys** or **cache identifiers**.

Example:

```python
cache_key = (user_id, date)
cache.get(cache_key)
```

### ⚡ Interview edge

Say:

> “Lists are for homogeneous, growable data; tuples are for heterogeneous, fixed-schema data.”

✅ Real use: representing `(latitude, longitude)`, database credentials, or config triples `(host, port, user)`.

---

## 🔹 SECTION 5 — Sets and Frozensets

Sets are **hash-based** collections of unique elements.

### 🧩 Mechanics

* Implemented as an **open-addressed hash table** (like dicts but only store keys).
* Average O(1) for membership tests.
* Unordered (no guarantee of element order, though insertion order is preserved since Py 3.7 by accident of dict implementation).

### 💡 Usage patterns

```python
seen = set()
for record in records:
    if record.id in seen:
        continue
    process(record)
    seen.add(record.id)
```

Perfect for deduplication in ingestion pipelines.

### **frozenset**

Immutable → can be used as a dict key or cached safely:

```python
permissions = frozenset(["read", "write"])
role_cache[permissions] = "editor"
```

---

## 🔹 SECTION 6 — Dictionaries (Hash Maps)

Your backend will live and die by dicts — they power:

* JSON parsing
* Environment configs
* Request/response bodies
* Internal dependency graphs

### 🧩 Internals

* Python 3.7+ dicts maintain **insertion order**.
* Implemented with two arrays: **hash table** + **value array**.
* Collision resolution → **open addressing** with quadratic probing.

### ⚡ Complexity

| Operation                | Avg Time |
| ------------------------ | -------- |
| Lookup / Insert / Delete | O(1)     |
| Iteration                | O(n)     |

### 🔐 Hashing Rules

* Keys must be **hashable** (immutable + stable `__hash__`).
* Custom classes can implement `__hash__` and `__eq__` to be keyable.

### 💼 Backend Examples

* Caching responses by `(method, url, params)` tuple keys.
* Dynamic routing maps: `route_handlers = {'/user': get_user}`
* Storing config overrides per environment.

---

## 🔹 SECTION 7 — Namedtuples & Dataclasses

### **namedtuple**

Immutable, lightweight record types.

```python
from collections import namedtuple
User = namedtuple('User', ['id', 'name', 'active'])
u = User(1, 'Shekhar', True)
```

✅ Great for read-only data and returning structured values without a class definition.

### **dataclass**

Adds mutability, type hints, defaults, and auto-generated methods.

```python
from dataclasses import dataclass

@dataclass
class User:
    id: int
    name: str
    active: bool = True
```

💡 Use cases:

* DTOs in FastAPI responses.
* Internal state objects passed between services.
* Works smoothly with Pydantic models.

⚠️ **Pitfall:** mutable default fields

```python
@dataclass
class Config:
    headers: dict = {}
# shared across instances!
```

✅ Fix:

```python
headers: dict = field(default_factory=dict)
```

---

## 🔹 SECTION 8 — Hashing, Equality & Identity

| Concept      | Operator / Function | Meaning                    |
| ------------ | ------------------- | -------------------------- |
| **Identity** | `is`                | same memory address        |
| **Equality** | `==`                | same value (`__eq__`)      |
| **Hashing**  | `hash(obj)`         | fixed int used by dict/set |

### 🧠 Why backend engineers care

* Cache keys must remain consistent across requests → use immutable, hashable types.
* Identity checks can mislead in async code when objects are copied across workers.

---

## 🧩 **Hands-On Mini-Tasks**

1. **Deduping Requests:**
   Given a list of API logs with request IDs, return only unique IDs using a set.

2. **Immutability Check:**
   Show the difference between `is` and `==` with small vs large ints and strings (`a = 256`, `b = 256`).

3. **Hashability Experiment:**
   Try using a list as a dict key → see `TypeError`.
   Convert it to a tuple → works.

4. **Namedtuple Usage:**
   Return structured DB rows as namedtuples instead of dicts for readability.

---

## 🧭 **Real-World Parallels**

| Structure     | Typical Backend Role                   | Why It Fits                      |
| ------------- | -------------------------------------- | -------------------------------- |
| **list**      | batches of records, API payload arrays | order matters, frequent mutation |
| **tuple**     | config tuples, cache keys              | immutable, hashable              |
| **set**       | deduping sessions, unique users        | O(1) membership                  |
| **dict**      | JSON, cache, env configs               | key-value mapping                |
| **dataclass** | DTOs, FastAPI responses                | clear schema, defaults           |
| **frozenset** | permission sets, cache keys            | immutable, hashable              |

---