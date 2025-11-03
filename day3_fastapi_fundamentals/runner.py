#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Practice Lab — FastAPI Fundamentals (Runner)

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
# from practice.api_basics import task_1
# from practice.pydantic_models import task_2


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

