# Name: Kasumi Thakur
# Roll Number: RU-25-10659
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

import math

def prime_check(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors = []
    divisor = 2
    while n > 1:
        if n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        else:
            divisor += 1
    return factors

def is_armstrong(n):
    digits = str(abs(n))
    power = len(digits)
    return sum(int(digit) ** power for digit in digits) == n

def is_palindrome(n):
    text = str(n)
    return text == text[::-1]

def gcd_lcm(a, b):
    gcd_value = math.gcd(a, b)
    lcm_value = abs(a * b) // gcd_value if gcd_value else 0
    return gcd_value, lcm_value

def number_pyramid(rows):
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def main():
    while True:
        print("\n--- NUMBER THEORY & PATTERN MENU ---")
        print("1. Prime check and prime factors")
        print("2. Armstrong and palindrome check")
        print("3. GCD and LCM")
        print("4. Numeric pyramid")
        print("5. Reserved future option")
        print("0. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        if choice == 0:
            print("Program ended.")
            break
        elif choice == 1:
            try:
                n = int(input("Enter a positive integer: "))
                if n < 1:
                    print("Number must be positive.")
                    continue
                print("Prime:", "Yes" if prime_check(n) else "No")
                print("Prime factors:", prime_factors(n) if n > 1 else "1 has no prime factors")
            except ValueError:
                print("Invalid number.")
                continue
        elif choice == 2:
            try:
                n = int(input("Enter an integer: "))
                print("Armstrong:", "Yes" if is_armstrong(n) else "No")
                print("Palindrome:", "Yes" if is_palindrome(n) else "No")
            except ValueError:
                print("Invalid number.")
                continue
        elif choice == 3:
            try:
                a = int(input("Enter first integer: "))
                b = int(input("Enter second integer: "))
                gcd_value, lcm_value = gcd_lcm(a, b)
                print("GCD:", gcd_value)
                print("LCM:", lcm_value)
            except ValueError:
                print("Invalid number.")
                continue
        elif choice == 4:
            try:
                rows = int(input("Enter number of rows (1-20): "))
                if not 1 <= rows <= 20:
                    print("Rows must be between 1 and 20.")
                    continue
                number_pyramid(rows)
            except ValueError:
                print("Invalid row count.")
                continue
        elif choice == 5:
            pass  # Placeholder for a future menu option.
            print("This option is reserved for future use.")
        else:
            print("Invalid choice. Try again.")
            continue

if __name__ == "__main__":
    main()
