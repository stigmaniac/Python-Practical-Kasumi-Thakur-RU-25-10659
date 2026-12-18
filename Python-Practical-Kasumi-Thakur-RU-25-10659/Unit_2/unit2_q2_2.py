# Name: Kasumi Thakur
# Roll Number: RU-25-10659
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operation_count = 0  # Global operation counter

def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = fibonacci(n - 1)
    sequence.append(sequence[-1] + sequence[-2] if len(sequence) > 1 else 1)
    return sequence

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    global operation_count
    operation_count += 1
    print(f"{message}, {name}!")

def add_operation(a, b=0):
    global operation_count
    operation_count += 1
    return a + b

def transform_pipeline(numbers, discount=10):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared

def main():
    while True:
        print("\n--- FUNCTIONAL DATA PIPELINE MENU ---")
        print("1. Fibonacci  2. Factorial  3. Recursive list sum")
        print("4. Recursive binary search  5. Scope and arguments demo")
        print("6. Data transformation pipeline  0. Exit")
        choice = input("Choose: ").strip()

        try:
            if choice == "0":
                break
            elif choice == "1":
                n = int(input("How many terms? "))
                print("Fibonacci:", fibonacci(n))
            elif choice == "2":
                n = int(input("Enter a non-negative integer: "))
                print("Factorial:", factorial(n))
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Value to find: "))
                print("Sorted list:", values)
                print("Index:", recursive_binary_search(values, target))
            elif choice == "5":
                greet()
                greet(name="Kasumi", message="Hello")
                print("Default-argument addition:", add_operation(10))
                print("Keyword-argument addition:", add_operation(a=10, b=5))
                print("Global operation count:", operation_count)
            elif choice == "6":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                discount = float(input("Discount percentage (0-100): "))
                if not 0 <= discount <= 100:
                    raise ValueError("Discount must be from 0 to 100.")
                cleaned, evens, discounted, squared = transform_pipeline(values, discount)
                print("After removing negatives:", cleaned)
                print("Even values:", evens)
                print("Discounted even values:", discounted)
                print("Squared even values:", squared)
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Input error:", error)

if __name__ == "__main__":
    main()
