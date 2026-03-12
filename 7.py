try:
    num = float(input("Enter a number: "))
    result = 20 / num
    print("Result:", result)
except (ValueError, TypeError, ZeroDivisionError):
    print("Error: Please enter a valid non-zero number.")
    