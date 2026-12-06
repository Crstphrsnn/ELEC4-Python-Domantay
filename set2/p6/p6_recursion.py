# Full name: Cristopherson T. Domantay
# Section: IV-BSIT-C


# Base case: 0! is 1. Recursive call: calculate factorial for n - 1.
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base cases: indexes 0 and 1 return themselves. Recursive calls: use the two prior indexes.
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: the sum through 0 is 0. Recursive call: sum through n - 1.
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base cases: empty input or a first-item match. Recursive call: search the tail of the list.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def main():
    while True:
        print("\n1. Factorial\n2. Fibonacci\n3. Sum\n4. Search\n5. Exit")
        choice = input("Choose: ").strip()
        if choice == "5":
            return
        if choice == "4":
            items = input("Items separated by spaces (up to 100): ").split()
            if len(items) > 100:
                print("Enter up to 100 items.")
                continue
            target = input("Target: ").strip()
            print(f"Found: {search(items, target)}")
            continue
        if choice not in {"1", "2", "3"}:
            print("Choose a number from 1 to 5.")
            continue

        maximum = 25 if choice == "2" else 100
        try:
            n = int(input(f"Enter n (0 to {maximum}): "))
            if not 0 <= n <= maximum:
                raise ValueError
        except ValueError:
            print(f"Enter a whole number from 0 to {maximum}.")
            continue

        if choice == "1":
            print(f"{n}! = {factorial(n)}")
        elif choice == "2":
            print(f"Fibonacci at zero-based index {n}: {fibonacci(n)}")
            print(f"First {n} terms:", [fibonacci(index) for index in range(n)])
        else:
            print(f"Sum from 1 to {n}: {sum_numbers(n)}")


if __name__ == "__main__":
    main()
