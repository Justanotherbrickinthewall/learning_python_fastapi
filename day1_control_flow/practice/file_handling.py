#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
File Handling Practice

Contains practice exercises for:
- Text file I/O operations
- CSV file parsing and analysis
"""

import csv


def file_handling_basics() -> None:
    """
    🧩 **Mini Task 5 — File Handling Basics**

    You'll now work with Python's built-in file I/O (`open`, `read`, `write`, and `with` context manager).

    Create a text file named **`data.txt`** with the following content:

    ```
    Python is fun
    Python is powerful
    Python is readable
    ```

    Then write a program that:

    1. Reads the file.
    2. Counts the total number of words.
    3. Finds and prints all **unique words**, sorted alphabetically.
    4. Displays both the total count and the list of unique words.
    """

    with open("data.txt", "w", encoding="utf-8") as f:
        f.write("Python is fun\n")
        f.write("Python is powerful\n")
        f.write("Python is readable\n")

    with open("data.txt", "r", encoding="utf-8") as f:
        content = f.read()

    words = content.split()
    unique_words_sorted = sorted(set(words), key=str.lower)
    print("Total words:", len(words))
    print("Unique sorted words:", unique_words_sorted)

def file_handling_csv() -> None:
    """
    🧩 **Mini Task 6 — Parse and Analyze a CSV File**

    You are given a CSV file called `people.csv` with the following content:

    ```
    name,age,city
    Alice,25,New York
    Bob,30,Boston
    Charlie,35,Chicago
    Alice,28,Boston
    ```

    **Your Task:**

    1. Read the CSV file (without using pandas).
    2. Find the **average age per city**.
    3. Print results sorted alphabetically by city name.

    **Expected Output Example:**

    ```
    Average ages by city:
    Boston → 29.0
    Chicago → 35.0
    New York → 25.0
    ```

    """

    with open("people.csv", "w", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "age", "city"])
        writer.writerow(["Alice", 25, "New York"])
        writer.writerow(["Bob", 30, "Boston"])
        writer.writerow(["Charlie", 35, "Chicago"])
        writer.writerow(["Alice", 28, "Boston"])
    
    city_ages = {}

    with open("people.csv", "r" , encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            city = row["city"]
            age = int(row["age"])
            city_ages.setdefault(city, []).append(age)

    
    for city in sorted(city_ages):
        ages = city_ages[city]
        avg = sum(ages) / len(ages)

        print(f"{city} -> {avg:.1f}")
    
