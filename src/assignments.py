"""Week 1 assignments: temperature converter, grade calculator, even/odd and prime checker."""

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

def temperature_converter():
    print("\nTemperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    choice = input("Choose 1 or 2: ")
    try:
        value = float(input("Enter temperature: "))
        if choice == "1":
            print(f"{value:.2f}°C = {celsius_to_fahrenheit(value):.2f}°F")
        elif choice == "2":
            print(f"{value:.2f}°F = {fahrenheit_to_celsius(value):.2f}°C")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Please enter a valid number.")

def grade_from_average(avg):
    if avg >= 90:
        return "A"
    if avg >= 80:
        return "B"
    if avg >= 70:
        return "C"
    if avg >= 60:
        return "D"
    return "F"

def student_grade_calculator():
    print("\nStudent Grade Calculator")
    try:
        count = int(input("How many subjects? "))
        if count <= 0:
            print("Number of subjects must be positive.")
            return
        marks = []
        for i in range(count):
            mark = float(input(f"Enter mark for subject {i + 1} (0-100): "))
            if not 0 <= mark <= 100:
                print("Marks must be between 0 and 100.")
                return
            marks.append(mark)
        average = sum(marks) / count
        print(f"Average: {average:.2f}")
        print(f"Grade: {grade_from_average(average)}")
    except ValueError:
        print("Please enter valid numeric values.")

def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True

def even_odd_prime_checker():
    print("\nEven/Odd and Prime Checker")
    try:
        number = int(input("Enter an integer: "))
        print("Even" if number % 2 == 0 else "Odd")
        print("Prime" if is_prime(number) else "Not prime")
    except ValueError:
        print("Please enter a whole number.")

def main():
    while True:
        print("\n=== Week 1 Assignments ===")
        print("1. Temperature converter")
        print("2. Student grade calculator")
        print("3. Even/odd and prime checker")
        print("0. Exit")
        choice = input("Select an option: ")
        if choice == "1":
            temperature_converter()
        elif choice == "2":
            student_grade_calculator()
        elif choice == "3":
            even_odd_prime_checker()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
