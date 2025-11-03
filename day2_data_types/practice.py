#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Practice Runner — Day 2
Run all tasks or a specific one.
Usage:
  python3 practice.py
  python3 practice.py 2
"""

import sys
from task1 import task_1
from task2 import task_2
# from task3 import task_3

TASKS = {
    "1": task_1,
    "2": task_2,
    # "3": task_3,
}

def _title(name: str):
    print("\n" + "=" * 80)
    print(name)
    print("=" * 80)

def main(argv):
    if len(argv) == 2:
        key = argv[1]
        func = TASKS.get(key)
        if not func:
            print(f"❌ Unknown task '{key}'. Options: {', '.join(TASKS)}")
            sys.exit(1)
        _title(f"Running Task {key}")
        func()
    else:
        for k, func in sorted(TASKS.items(), key=lambda kv: int(kv[0])):
            _title(f"Running Task {k}")
            func()

if __name__ == "__main__":
    main(sys.argv)
