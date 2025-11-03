# Template Structure Documentation

This document describes the standardized structure for each day in the 7-Day Python + FastAPI study plan.

---

## 📁 Folder Structure

Each day follows this structure:

```
day{N}_{topic}/
├── learn.md                    # Phase 1: Learning notes
├── interview_prep.md           # Phase 3: Interview questions & coding challenges
├── runner.py                   # Task runner for practice exercises
├── practice/                   # Phase 2: Practice code modules
│   ├── __init__.py
│   ├── module1.py              # Grouped by topic
│   ├── module2.py
│   └── ...
└── [data files]                # CSV, JSON, etc. as needed
```

---

## 📝 File Templates

### 1. `learn.md` Template

```markdown
# Day {N} — {Topic Title}

> **Goal:** {Brief goal statement}

---

## 📚 Learning Topics

### {Topic 1}

- Concept explanation
- Code examples
- Internal mechanics
- Backend relevance

### {Topic 2}

...

---

## 🧩 Mini Projects

_Add your notes and learnings from practice exercises here_

---

## ✅ Summary

_Document key takeaways after completing the day_
```

**Key Elements:**

- Goal statement at the top
- Sections for each major topic
- Code examples with explanations
- Backend relevance notes
- Summary section for reflection

---

### 2. `interview_prep.md` Template

````markdown
# Day {N} — Interview Prep: {Topic}

> **Goal:** Prepare for interview questions on {topic areas}

---

## 📋 Conceptual Questions

### Question 1: {Topic}

**Q: {Question text}**

**Answer Notes:**

- Key points
- Code examples
- Backend relevance

---

## 💻 Coding Challenges

### Challenge 1: {Description}

**Problem:**
{Problem statement}

**Requirements:**

- Requirement 1
- Requirement 2

**Solution Template:**

```python
def solution():
    # Your code here
    pass
```
````

**Hints:**

- Hint 1
- Hint 2

---

## 🎯 Interview Tips

_Tips specific to this day's topics_

---

## 📝 Self-Assessment Checklist

Before moving to Day {N+1}, ensure you can:

- [ ] Checklist item 1
- [ ] Checklist item 2

````

**Key Elements:**
- Conceptual questions with answers
- Coding challenges with templates
- Interview tips
- Self-assessment checklist

---

### 3. `runner.py` Template

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Practice Lab — {Topic} (Runner)

Usage:
  python3 runner.py           # runs all tasks in order
  python3 runner.py 1         # runs only Task 1
  python3 runner.py 2         # runs only Task 2

Structure:
  • Each mini-task is defined as a function in practice modules
  • Each function starts with a docstring (problem + objective)
  • After solving, you write your notes/observations inside the docstring
  • Register new tasks in the TASKS dictionary at the bottom
"""

from __future__ import annotations
import sys
from typing import Callable, Dict

# Import practice functions here as you create them
# from practice.module1 import task_1
# from practice.module2 import task_2


# ---------------------------------------------------------------------------
# 🧭 Runner
# ---------------------------------------------------------------------------
TASKS: Dict[str, Callable[[], None]] = {
    # Add tasks here as you create them
    # "1": task_1,
    # "2": task_2,
}

def main(argv: list[str]) -> None:
    if len(argv) == 2:
        key = argv[1]
        func = TASKS.get(key)
        if not func:
            print(f"❌ Unknown task '{key}'. Available tasks: {', '.join(sorted(TASKS))}")
            sys.exit(1)
        func()
    else:
        if not TASKS:
            print("⚠️  No tasks registered yet. Add tasks to TASKS dictionary in runner.py")
            sys.exit(0)
        for key in sorted(TASKS, key=lambda s: int(s)):
            TASKS[key]()


if __name__ == "__main__":
    main(sys.argv)
````

**Key Elements:**

- Usage instructions in docstring
- Type hints for clarity
- TASKS dictionary for task registration
- Error handling for invalid task IDs
- Runs all tasks if no argument provided

---

### 4. Practice Module Template (`practice/module1.py`)

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
{Module Description}

Contains practice exercises for:
- Topic 1
- Topic 2
"""


def task_1() -> None:
    """
    🧩 Mini Task {N} — {Task Title}

    Problem Statement:
    ------------------
    {Detailed problem description}

    Requirements:
    - Requirement 1
    - Requirement 2

    Expected Output:
    {Example output}

    My Notes (fill as you practice):
    - Observation 1
    - Observation 2

    Improvements:
    - Improvement idea 1
    - Improvement idea 2
    """
    # Your solution code here
    pass


def task_2() -> None:
    """
    🧩 Mini Task {N+1} — {Task Title}

    ...
    """
    # Your solution code here
    pass
```

**Key Elements:**

- Module-level docstring describing purpose
- Each function has comprehensive docstring with:
  - Task title and number
  - Problem statement
  - Requirements
  - Expected output
  - Notes section for observations
  - Improvements section for reflection
- Type hints (`-> None`)

---

## 🔄 Workflow Pattern

### Phase 1: Learn

1. Read `learn.md` thoroughly
2. Study code examples
3. Take notes on unfamiliar concepts
4. Review backend relevance sections

### Phase 2: Practice

1. Navigate to day folder
2. Create practice modules in `practice/` directory
3. Implement solutions in functions
4. Register functions in `runner.py` TASKS dictionary
5. Run exercises: `python3 runner.py`
6. Add observations and improvements to docstrings

### Phase 3: Interview Prep

1. Review `interview_prep.md`
2. Answer conceptual questions out loud
3. Solve coding challenges
4. Review self-assessment checklist
5. Identify gaps and revisit `learn.md` if needed

---

## 📋 Naming Conventions

### Folder Names

- Format: `day{N}_{topic}`
- Use lowercase with underscores
- Examples: `day1_control_flow`, `day3_fastapi_fundamentals`

### Practice Module Names

- Descriptive, lowercase with underscores
- Examples: `control_flow.py`, `comprehensions.py`, `file_handling.py`

### Function Names

- Snake_case
- Descriptive but concise
- Examples: `fizzbuzz()`, `word_frequency()`, `group_by_department()`

### Task IDs

- Simple integers as strings in TASKS dictionary
- Sequential: "1", "2", "3", etc.

---

## ✅ Quality Checklist

Before considering a day complete:

- [ ] `learn.md` has comprehensive notes on all topics
- [ ] All practice exercises are implemented and tested
- [ ] All tasks are registered in `runner.py`
- [ ] Practice functions have complete docstrings
- [ ] `interview_prep.md` has questions and challenges
- [ ] Self-assessment checklist is completed
- [ ] Code follows Python style guidelines
- [ ] All files are properly formatted

---

## 🔗 Cross-References

- Use `GLOSSARY.md` to find which day covers a topic
- Use `README.md` for overall navigation and usage
- Reference previous days' solutions when building on concepts

---

## 📚 Additional Resources

- Each day should link to relevant external resources if needed
- Document common pitfalls and gotchas
- Include "Backend Relevance" sections to connect concepts to real-world use

---

**This structure ensures consistency and makes it easy to navigate and review the entire 7-day plan.**
