try:
 num1 = float(input("Enter the first number: "))
 num2 = float(input("Enter the second number: "))
 result = num1 + num2
except ValueError:
 print("Error: Please enter valid numbers.")
else:
 print("Result:", result)
 print("Addition successful")
finally:
 print("Execution completed")

 