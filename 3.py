try:
 num = int(input("Enter a number: "))
 result = 50 / num
except ZeroDivisionError:
 print("Error: Cannot divide by zero.")
else:
 print("Result:", result)
 print("Division successful")
finally:
 print("Program finished")