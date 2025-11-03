#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Comprehensions Practice

Contains practice exercises for:
- List comprehensions
- Dictionary comprehensions
- Set comprehensions
"""


def comprehension_easy() -> None:
    """
    🧩 **Mini Task 4 — Comprehension Practice**

    Given:
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    Write code to:

    1. Create a list containing **squares of even numbers**.
    2. Create a dictionary mapping each **odd number → its square**.
    3. Create a set containing all **unique remainders** when dividing numbers by 3.
    """

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    even_squared_numbers = [n**2 for n in numbers if n%2 == 0]
    dict_odd_numbers_to_square = {n: n**2 for n in numbers if n%2 != 0}
    uniques_remainders_of_3 = set([n%3 for n in numbers])
    print(even_squared_numbers)
    print(dict_odd_numbers_to_square)
    print(uniques_remainders_of_3)

    # Improvements:
    # 1. Naming matters for some interviewers - Keep the names concise but clear 
    #     even_squared_numbers -> even_squares
    #     dict_odd_numbers_to_square -> odd_square_map
    #     uniques_remainders_of_3 -> unique_remainders
    # 2. Set Comprehension - Instead of wrapping with with set() drectly use {n % 3 for n in numbers}

