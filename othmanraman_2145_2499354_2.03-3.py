#1 Quadratic Equation Solver
import math
import random
# Name: quad_solve
# Purpose: Finds solutions to the equation ax^2 + bx + c = 0
# Input(s): a, b, c (floats)
# Return(s): list of solutions rounded to two decimals OR the string "not real" if no real solutions exist
def quad_solve(a, b, c):
    if (b**2 - 4*a*c) < 0:
        return "not real"
    root1 = (-b + math.sqrt(b**2 - 4*a*c)) / (2*a)
    root2 = (-b - math.sqrt(b**2 - 4*a*c)) / (2*a)
    root1 = float(f"{root1:.2f}")
    root2 = float(f"{root2:.2f}")
    return [root1, root2]
try:
    a = float(input("Enter value for a: "))
    b = float(input("Enter value for b: "))
    c = float(input("Enter value for c: "))
    result = quad_solve(a, b, c)
    print("Solutions:", result)
except ValueError:
    print("Please enter valid numeric values.")
#2 Temperature Conversion
#Name: temp_converter
#Purpose: Converts temperature between Fahrenheit and Celsius
#Input(s): current_temp (float), choice (int)
#1=Fahrenheit to Celsius
#2=Celsius to Fahrenheit
# Return(s): converted temperature (float)
def temp_converter(current_temp, choice):
    if choice == 1:
        return round((current_temp-32)*5/9, 2)
    elif choice == 2:
        return round(current_temp*9/5+32, 2)
#Name: weather_forecast
#Purpose: Prints a weather forecast based on temperature
#Input(s): temperature (float), temp_type_num (int)
#1=Fahrenheit, 2=Celsius
#Return(s): None
def weather_forecast(temperature, temp_type_num):
    rain_chance = random.randint(0, 100)
    if temp_type_num == 1:
        if temperature <= 40:
            forecast = "Cold, need winter jacket!"
        elif temperature < 65:
            forecast = "Cool, sweater weather!"
        elif temperature < 82:
            forecast = "Perfect, very comfortable."
        else:
            forecast = "Too hot, don’t melt!"
    else:
        if temperature <= 4:
            forecast = "Cold, need winter jacket!"
        elif temperature < 18.5:
            forecast = "Cool, sweater weather!"
        elif temperature < 27.8:
            forecast = "Perfect, very comfortable."
        else:
            forecast = "Too hot, don’t melt!"
    print(f"Today’s weather will be {forecast} with a {rain_chance}% chance of rain.")
while True:
    print("\nWelcome to the weather forecast!")
    print("1 - Fahrenheit to Celsius")
    print("2 - Celsius to Fahrenheit")
    print("Type quit to exit.")
    choice = input("Please make your selection: ")
    if choice.lower() == "quit":
        break
    try:
        choice = int(choice)
        if choice not in [1, 2]:
            print("Invalid choice. Try again.")
            continue
        temp = float(input("Please enter the temperature: "))
        converted_temp = temp_converter(temp, choice)
        if choice == 1:
            print(f"It is {converted_temp} degrees Celsius.")
            weather_forecast(converted_temp, 2)
        else:
            print(f"It is {converted_temp} degrees Fahrenheit.")
            weather_forecast(converted_temp, 1)
    except ValueError:
        print("Invalid input. Please enter numeric values.")
#Name: check_prime
#Purpose: Determines whether a number is prime
#Input(s): num (int)
#Return(s): True if prime, False otherwise
def check_prime(num):
    if num<=1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num%i == 0:
            return False
    return True
#Name: create_prime_factors
#Purpose: Creates a list of prime factors of a number
#Input(s): num (int)
#Return(s): list of prime factors
def create_prime_factors(num):
    factors = []
    divisor = 2
    while num > 1:
        if num % divisor == 0:
            if check_prime(divisor):
                factors.append(divisor)
            num //= divisor
        else:
            divisor += 1
    return factors
while True:
    try:
        user_num = int(input("\nEnter an integer (or type -1 to quit): "))
        if user_num == -1:
            break
        print("Choose an option:")
        print("1 Check if the number is prime")
        print("2 Show prime factorization")
        option = int(input("Your choice: "))
        if option==1:
            if check_prime(user_num):
                print(f"{user_num} is a prime number.")
            else:
                print(f"{user_num} is NOT a prime number.")
        elif option==2:
            factors=create_prime_factors(user_num)
            print(f"Prime factors of {user_num}: {factors}")
        else:
            print("Invalid option. Try again.")
    except ValueError:
        print("Invalid input. Please enter integers only.")
