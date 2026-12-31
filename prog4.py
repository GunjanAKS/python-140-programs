# Program 4: Swap two variables

# Input two variables
a = input("Enter the value of the first variable (a): ")
b = input("Enter the value of the second variable (b): ")

# Display the original values
print("Original values: a =", a, ", b =", b)

# Swap the values using a temporary variable
temp = a
a = b
b = temp

# Display the swapped values
print("Swapped values: a =", a, ", b =", b)