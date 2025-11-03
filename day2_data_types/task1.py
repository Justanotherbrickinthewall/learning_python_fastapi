
def task_1() -> None:
    """
    Mini Task 1 — Mutability Experiment

    Problem:
      Part A (Lists — mutable)
        1) Create a = [1, 2, 3]
        2) Assign b = a
        3) Mutate b via b.append(4)
        4) Print a, b, and (a is b)

      Part B (Tuples — immutable)
        1) Create x = (1, 2, 3)
        2) Assign y = x
        3) Concatenate y = y + (4,)
        4) Print x, y, and (x is y)

    What to observe:
      - Lists share the same underlying object; mutating one reflects in the other.
      - Tuples are immutable; concatenation creates a new object with a new identity.

    My Notes (fill as you practice):
      - Expected vs actual output:
      - Why list shows same reference but tuple doesn’t:
      - Backend relevance (shared mutable state, caching keys, etc.):
    """
    print("Task 1 — Mutability Experiment")

    print("Part A — List (mutable)")
    a = [1, 2, 3]
    b = a
    b.append(4)
    print("a:", a)
    print("b:", b)
    print("a is b:", a is b)  # True: same object reference

    print("\nPart B — Tuple (immutable)")
    x = (1, 2, 3)
    y = x
    y = y + (4,)  # creates a NEW tuple object
    print("x:", x)
    print("y:", y)
    print("x is y:", x is y)  # False: different objects

