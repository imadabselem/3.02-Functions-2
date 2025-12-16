############Imports############################

import random

#########  Define Variables #######################



#########  Define Functions #######################

#Name: quad_solve
#Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and returns the result. Uses the quadratic formula.
#Input(s): a, b, and c (floats)
#Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic rounded to the hundredths place.)
def quad_solve (a,b,c):
    x= (b**2) - (4*a*c)
    if x >= 0:
        k= x**(1/2)
        j= -1*b
        solution_1 = float((j-k)/(2*a))
        solution_2 = float((j+k)/(2*a))
        solution_1 = round(solution_1 ,2)
        solution_2 = round(solution_2 ,2)
        return (solution_1,solution_2)
    elif x < 0:
        return "Not real"
    
#Name: temperature_conversion
#Purpose: Converts temperature between Celsius and Fahrenheit
#Inputs: temperature_number (float), choice (int)
#Returns: converted temperature (float)
def temperature_conversion(temperature_number, choice):
    if choice == 2:  # C to F
        return temperature_number * 9 / 5 + 32
    elif choice == 1:  # F to C
        return (temperature_number - 32) * 5 / 9
    else:
        return None

#Name: weather_forecast
#Purpose: Prints the weather forecast based on temperature
#Inputs: temperature (float), choice (int)
#Returns: None
def weather_forecast(temperature, choice):
    rain_chance = random.randint(0, 100)
    if choice == 1:  # Converted to Celsius
        if temperature <= 4:
            forecast = "Cold, need winter jacket!"
        elif temperature < 18.5:
            forecast = "Cool, sweater weather!"
        elif temperature < 27.8:
            forecast = "Perfect, very comfortable."
        else:
            forecast = "Too hot, don’t melt!"
        print(f"It is {temperature} degrees Celsius. Today’s weather will be {forecast} with a {rain_chance}% chance of rain.")
    else:  # Converted to Fahrenheit
        if temperature <= 40:
            forecast = "Cold, need winter jacket!"
        elif temperature < 65:
            forecast = "Cool, sweater weather!"
        elif temperature < 82:
            forecast = "Perfect, very comfortable."
        else:
            forecast = "Too hot, don’t melt!"
        print(f"It is {temperature} degrees Fahrenheit. Today’s weather will be {forecast} with a {rain_chance}% chance of rain.")

#Name: check_prime
#Purpose: Tells the user whether a number is prime or not
#Inputs: User number
#Returns: If the number is prime or not
def check_prime(number):
    if number <= 1:
        return False
    divisor = 2
    while divisor < number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True

#Name: create_prime_factors
#Purpose: Finds prime factors of users number
#Inputs: number (int)
#Returns: List of prime factors
def create_prime_factors(number):
    factors = []
    divisor = 2
    while number > 1:
        if number % divisor == 0:
            factors.append(divisor)
            number = number // divisor
        else:
            divisor += 1
    return factors

############MAIN PROGRAM ######################

weather = True
while weather:
    units = input("Welcome to the weather forecast! Would you like to convert from \n1)Fahrenheit to Celsius or\n2)Celsius to Fahrenheit?\n or type quite to leave\n Pick 1 or 2.")
    if units == "1":
        temp = float(input("Enter the temperature: "))
        choice = int(units)
        converted_temp = temperature_conversion(temp, choice)
        weather_forecast(converted_temp, choice)
    elif units == "2":
        temp = float(input("Enter the temperature: "))
        choice = int(units)
        converted_temp = temperature_conversion(temp, choice)
        weather_forecast(converted_temp, choice)
    elif units == "quit":
        weather = False
    else:
        print("Invalid choice. Please try again.")
print("Goodbye.")


try:
    user_number = int(input("Give me an integer: "))
    choice = input(
        "Choose an option:\n1) Check if the number is prime\n2) Get the prime factorization\nEnter 1 or 2:")
    if choice == "1":
        if check_prime(user_number):
            print(f"{user_number} is a prime number.")
        else:
            print(f"{user_number} is not a prime number.")
    elif choice == "2":
        factors = create_prime_factors(user_number)
        print(f"Prime factors of {user_number}: {factors}")
    else:
        print("Invalid choice.")
except:
    print("Please give a valid integer.")


