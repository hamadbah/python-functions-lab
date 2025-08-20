# Exercise 1
def calculate_area_triangle(base, height):
    area = (base * height) / 2
    return area

print('Exercise 1:', calculate_area_triangle(10, 5))
print('Exercise 1:', calculate_area_triangle(7, 3))

# Exercise 2
def simple_interest(principle, rate, time):
    interest = (principle * rate * time) / 100
    return interest

print('Exercise 2:', simple_interest(1000, 5, 2))
print('Exercise 2:', simple_interest(1500, 3.5, 5))

# Exercise 3
def apply_discount(price, discount_percent):
    if discount_percent < 0 or discount_percent > 100:
        return "Invalid discount percentage."
    discount_amount = (price * discount_percent) / 100
    new_price = price - discount_amount
    return new_price

print('Exercise 3:', apply_discount(100, 25))
print('Exercise 3:', apply_discount(80, 10))

# Exercise 4
def convert_temperature(temp, unit):
    unit = unit.upper()
    if unit == 'C':
        return (temp * 9/5) + 32
    elif unit == 'F':
        return (temp - 32) * 5/9
    else:
        return "Invalid unit. Use 'C' for Celsius or 'F' for Fahrenheit."

print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'F'))

# Exercise 5
def sum_to(n):
    return n * (n + 1) // 2

print('Exercise 5:', sum_to(6))
print('Exercise 5:', sum_to(10))

# Exercise 6
def largest(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3

print('Exercise 6:', largest(1, 2, 3))
print('Exercise 6:', largest(100, 60, 33))
print('Exercise 6:', largest(33, 21, 7))

# Exercise 7 
def calculate_tip(bill,percente):
    tip = (bill * percente) / 100
    return tip

print('Exercise 7:', calculate_tip(50, 20))
print('Exercise 7:', calculate_tip(100, 25))

# Exercise 8
def product(*args):
    result = 1
    for num in args:
        result *= num
    return result

print('Exercise 8:', product(-1, 4))
print('Exercise 8:', product(2, 5, 5))
print('Exercise 8:', product(1, 2, 3, 4))   

# Exercise 9
def basic_calculator(num1, num2, operation):
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "divide":
        return num1 / num2
    else:
        return "Invalid operation. Use 'add', 'subtract', 'multiply', or 'divide'."

print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))
print('Exercise 9 Result:', basic_calculator(10, 5, "add"))
print('Exercise 9 Result:', basic_calculator(10, 5, "multiply"))
print('Exercise 9 Result:', basic_calculator(10, 5, "divide"))