# Print a welcome message
print("=== Temperature Converter ===")
print("Convert Celsius to Fahrenheit")
print()

# TODO: Get temperature in Celsius from user
# Hint: Use input() with a prompt
c = input("Enter the temperature in celsius:")

# TODO: Convert the input string to a number
# Hint: Should you use int() or float()?

c = float(c)

# TODO: Calculate Fahrenheit
# Formula: F = C × 9/5 + 32
f = c * 9 / 5 + 32

# TODO: Display the result
# Show both the Celsius and Fahrenheit values

# TODO: Display the result
# show both the celsius and Fahrenheit values
print (c, "degrees Celsius =", f, "degrees Fahrenheit")


print()
print("Thank you for using the Temperature Converter!")