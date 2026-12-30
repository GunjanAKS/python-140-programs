print("program to do arithmetical operations addition and division.") 

# Addition of two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
sum_result = num1 + num2
print(f'The sum of {num1} and {num2} is: {sum_result}')



#DIVISION OF TWO NUMBERS
num3 = float(input("Enter first number: "))
num4 = float(input("Enter second number: "))
if num4 == 0:
    print("Error: Division by zero is not allowed.")
else:
    division_result = num3 / num4
    print(f'The division of {num3} by {num4} is: {division_result}')
    
