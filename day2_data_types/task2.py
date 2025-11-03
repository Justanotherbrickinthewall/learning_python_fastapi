def task_2() -> None:
    """
    🧠 Mini Task 2 — Identity vs Equality

    Concept Focus:
      Distinguish between *identity* and *equality* in Python objects.

    Challenge:
      Write a short experiment that clearly shows at least three different cases
      where `is` and `==` behave differently.
      Pick your own objects — they could be numbers, strings, lists, tuples, or even custom classes.

    Constraints:
      • At least one mutable object.
      • At least one immutable object.
      • One case that surprises you (e.g., something that’s True when you’d expect False).

    Deliverables:
      • Print statements that make it obvious what’s being compared.
      • One-paragraph observation in comments explaining *why* each result occurs.

    Learning Goal:
      Train your instinct to choose between `is` (identity) and `==` (value comparison)
      when writing or reviewing backend code.
    """
    print("Task 2 — Identity vs Equality")
    print("A. List(mutable)")

    a = [1, 2, "Hello"]
    b = [1, 2]
    b.append("Hello")

    print("a == b:", a == b)
    print("a is b:", a is b)

    print("B. List(mutable)")

    a = [1, 2, "Hello"]
    b = a
    b.append("Hello")

    print("a == b:", a == b)
    print("a is b:", a is b)

    print("C. Touples(immutable)")

    a = (1, 2, "Hello")
    b = a

    print("a == b:", a == b)
    print("a is b:", a is b)

    print("D. Touples(immutable)")

    a = (1, 2, "Hello")
    b = a

    b = b + (4,)

    print("a == b:", a == b)
    print("a is b:", a is b)

    print("E. List(mutable)")

    a = [1, 2, "Hello"]
    b = a
    b = b + []

    print("a and b:", a, b)

    print("a == b:", a == b)
    print("a is b:", a is b)

    print("F. List(mutable)")

    a = [1, 2, "Hello"]
    b = a
    b = b + ["World"]

    print("a and b:", a, b)

    print("a == b:", a == b)
    print("a is b:", a is b)

    print("G. List(mutable)")

    a = [1, 2, "Hello"]
    b = a
    b += ["World"]

    print("a and b:", a, b)

    print("a == b:", a == b)
    print("a is b:", a is b)

