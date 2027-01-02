# Program 6: Convert kilometers to miles
kilometers = float(input("Enter distance in kilometers: "))
conversion_factor = 0.621371  # Conversion factor: 1 kilometer = 0.621371 miles
if kilometers < 0 :
  print("Distance cannot be Negative")
else:
miles = kilometers * conversion_factor
print("Distance in miles:", miles)
