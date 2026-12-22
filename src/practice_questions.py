"""Week 1 practice questions."""

import math

def area_of_circle():
    radius = float(input("Enter circle radius: "))
    if radius < 0:
        print("Radius cannot be negative.")
        return
    print(f"Area = {math.pi * radius ** 2:.2f}")

def even_or_odd():
    number = int(input("Enter an integer: "))
    print("Even" if number % 2 == 0 else "Odd")

def factorial_recursive(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n in (0, 1):
        return 1
    return n * factorial_recursive(n - 1)

def factorial():
    number = int(input("Enter a non-negative integer: "))
    print(f"Factorial = {factorial_recursive(number)}")

def count_vowels_consonants():
    value = input("Enter a string: ")
    vowels = sum(1 for ch in value.lower() if ch in "aeiou")
    consonants = sum(1 for ch in value.lower() if ch.isalpha() and ch not in "aeiou")
    print(f"Vowels: {vowels}")
    print(f"Consonants: {consonants}")

def fibonacci():
    terms = int(input("Enter number of terms: "))
    if terms < 0:
        print("Please enter zero or a positive number.")
        return
    sequence = []
    a, b = 0, 1
    for _ in range(terms):
        sequence.append(a)
        a, b = b, a + b
    print("Fibonacci sequence:", sequence)

def main():
    actions = {
        "1": ("Area of a circle", area_of_circle),
        "2": ("Even or odd", even_or_odd),
        "3": ("Factorial using recursion", factorial),
        "4": ("Count vowels and consonants", count_vowels_consonants),
        "5": ("Fibonacci sequence", fibonacci),
    }
    while True:
        print("\n=== Week 1 Practice Questions ===")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        print("0. Exit")
        choice = input("Select an option: ")
        if choice == "0":
            break
        action = actions.get(choice)
        if action:
            try:
                action[1]()
            except ValueError as error:
                print("Invalid input:", error)
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
