
# Function calls#

# Name: quad_solve
# Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and
#   returns the result. Uses the quadratic formula:
#      -b +/- sqrt(b^2 - 4ac)
#  x=  ----------------------
#               2a
# Input(s): a, b, and c (floats) <- you may assume user will enter floats
# Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic rounded to the hundredths place.)

# Name: weather_forcast
# Purpose: Converts a user given temp to the other type of temp, and then predicts the weather of the day.
# Input(s): 2 integers, one temperature and one conversion choice
# Return(s): None

# Name: check_prime
# Purpose: Tells whether the user given integer is prime or not.
# Input(s): 1 Integer
# Return(s): 1 Boolean

# Name: create_prime_factors
# Purpose: Finds prime factors of an integer.
# Input(s): 1 Integer
# Return(s): 1 List of the numebrs prime factors

#Imports#

import math, random

#Functions#

def quad_solve(a, b, c):
    solutions_list = []
    partial = b**2 - 4*a*c
    if partial < 0:
        return "No real Solutions."
    partialroot = math.sqrt(partial)
    x1 = (-b + partialroot) / (2*a)
    x2 = (-b - partialroot) / (2*a)
    solutions_list.append(round(x1, 2))
    solutions_list.append(round(x2, 2))
    return solutions_list

def weather_forcast(current_temp, choice):
    if choice == 1:
        typet = "Celsius"
        new_temp = (current_temp - 32) * 5/9
        if new_temp <= 4:
            predict = "Cold, need winter jacket!"
        elif new_temp < 18.5:
            predict = "Cool, sweater weather!"
        elif new_temp < 27.8:
            predict = "Perfect, very comfortable."
        else:
            predict = "Too hot, don't melt!"
    elif choice == 2:
        typet = "Fahrenheit"
        new_temp = current_temp * 9/5 + 32
        if new_temp <= 40:
            predict = "Cold, need winter jacket!"
        elif new_temp < 65:
            predict = "Cool, sweater weather!"
        elif new_temp < 82:
            predict = "Perfect, very comfortable."
        else:
            predict = "Too hot, don't melt!"
    rain = random.randint(0, 100)
    print(f"It is {new_temp:.1f} degrees {typet}. "
          f"Today’s weather will be {predict} "
          f"with a {rain}% chance of rain.")

def check_prime(num):
    if num <= 1:
        return False

    div = 2
    while div < num:
        if num % div == 0:
            return False
        div += 1

    return True

def create_prime_factors(num):
    factors = []
    div = 2

    while num > 1:
        if num % div == 0:
            if check_prime(div):
                factors.append(div)
            num = num // div
        else:
            div += 1

    return factors

# Main Code #

print(quad_solve(1, -4, 4))
again = True
while again:
    convert = input('''Welcome to the weather forecast! Would you like to convert from 

1. Fahrenheit to Celsius

2. Celsius to Fahrenheit

Type 1, 2, or quit to exit.

User input: ''')
    if convert.lower() == "quit":
        print("Okay goodbye!")
        break
    if convert == "1":
        temp = float(input("Enter temperature in Fahrenheit: "))
        weather_forcast(temp, 1)
    elif convert == "2":
        temp = float(input("Enter temperature in Celsius: "))
        weather_forcast(temp, 2)
    else:
        print("Invalid choice. Try again.")
try:
    user_num = int(input("Enter an integer: "))
    choice = input('''What would you like to do?
        1. Check if the number is prime
        2. Get the prime factorization
        Enter 1 or 2: ''')
    if choice == "1":
        if check_prime(user_num):
            print(f"{user_num} is a prime number.")
        else:
            print(f"{user_num} is NOT a prime number.")
    elif choice == "2":
        factors = create_prime_factors(user_num)
        print(f"The prime factors of {user_num} are: {factors}")
    else:
        print("Invalid choice. Please enter 1 or 2.")
except ValueError:
    print("Invalid input. Please enter an integer.")




