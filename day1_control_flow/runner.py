#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Practice Lab — Python Core Concepts (Runner)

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

from practice.control_flow import fizzbuzz, wordfreq, group_employee_by_department
from practice.comprehensions import comprehension_easy
from practice.file_handling import file_handling_basics, file_handling_csv


# ---------------------------------------------------------------------------
# 🧭 Runner
# ---------------------------------------------------------------------------
TASKS: Dict[str, Callable[[], None]] = {
    # control_flow
    "1": fizzbuzz,
    "2": wordfreq,
    "3": group_employee_by_department,
    # comprehensions            
    "4": comprehension_easy,
    # file_handling
    "5": file_handling_basics,
    "6": file_handling_csv,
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
        for key in sorted(TASKS, key=lambda s: int(s)):
            TASKS[key]()


if __name__ == "__main__":
    main(sys.argv)

