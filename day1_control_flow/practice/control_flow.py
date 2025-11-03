#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Control Flow & Data Structures Practice

Contains practice exercises for:
- Conditional statements and loops
- Data structures (lists, dictionaries)
- Grouping and aggregating data
"""


def fizzbuzz():
    """
    🧩 Mini Task 1 — Conditional & Loop Basics

    Problem Statement:
    ------------------
    Write a function that prints numbers from 1 to 20 inclusive.
    - For multiples of 3, print "Fizz"
    - For multiples of 5, print "Buzz"
    - For multiples of both 3 and 5, print "FizzBuzz"
    - Otherwise, print the number itself.
    """
    for i in range(1, 21):
        print_str = ""
        if (i%3 == 0 and i%5 == 0):
            print_str += "FizzBuzz"
        elif (i%3 == 0):
            print_str += "Fizz"
        elif (i%5 == 0):
            print_str += "Buzz"
        else:
            print_str += str(i)
        print(print_str)
        
        

def wordfreq() -> None:
    """
    🧩 **Mini Task 2 — Data Structures Warm-up**

    Given a list of words:
    words = ["apple", "banana", "apple", "cherry", "banana", "banana"]

    Write code to:

    1. Remove duplicates while preserving the original order.
    2. Count how many times each word appears and store it in a dictionary mapping `word → count`.

    """
    words = ["apple", "banana", "apple", "cherry", "banana", "banana"]
    word_dict = {}
    unique_words = []
    for word in words:
        if word in word_dict:
            word_dict[word] += 1
        else:
            word_dict[word] = 1
            unique_words.append(word)
    print(unique_words)
    print(word_dict)

    # Improvements:
    # 1. Use Counter from collections to create word_dict
    # 2. Use list(dict.fromkeys(words)) for uniques words - More pythonic

def group_employee_by_department () -> None:
    """

    🧩 **Mini Task 3 — Group Employees by Department (Basic Version)**

    Given:
    data = [
        ("Alice", "Engineering"),
        ("Bob", "Design"),
        ("Charlie", "Engineering"),
        ("Dave", "Design"),
        ("Eve", "Engineering"),
    ]

    Write code that groups employees by their department using only core Python structures (lists and dicts).
    {
        "Engineering": ["Alice", "Charlie", "Eve"],
        "Design": ["Bob", "Dave"]
    }

    """
    data = [
        ("Alice", "Engineering"),
        ("Bob", "Design"),
        ("Charlie", "Engineering"),
        ("Dave", "Design"),
        ("Eve", "Engineering"),
    ]

    grouped_emps = {}

    for emp in data:
        name, dep = emp
        if dep not in grouped_emps:
            grouped_emps[dep] = [name]
        else:
            grouped_emps[dep].append(name)

    print(grouped_emps)

    # Improvements:
    # 1. Instead of If else to check the key exists use setdefault `grouped_emps.setdefault(dep, []).append(name)`
    # 2. We can directly use `for name, dep in data:` instead of first initializing emp

