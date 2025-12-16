# Name: quad_solve
# Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and
#   returns the result. Uses the quadratic formula:
#      -b +/- sqrt(b^2 - 4ac)
#  x=  ----------------------
#               2a
# Input(s): a, b, and c (floats) <- you may assume user will enter floats
# Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic rounded to the hundredths place.)

def quad_solve(a,b,c):
    a = float(a)
    b = float(b)
    c = float(c)
    nico = ((-b)+(b**2)-(4*a)*c/(2*a))
    nico2 = ((-b)+(b**2)-(4*a)*c/(2*a))
    nico = ((nico*100)//1)/100
    nico2 = ((nico*100)//1)/100
    solutions_list = [nico, nico2]
    return solutions_list
print(quad_solve(6,7,8))

#------------------------------------------------------------------------------------------------------

# Name: temp_converter
# Purpose: Converts temperatures either from F→C or C→F
# Inputs: current_temp (float), choice (1 for F→C, 2 for C→F)
# Returns: new temperature as a float

def temp_converter(current_temp, choice):
    if choice == 1:
        return round((current_temp - 32) * (5/9), 2)
    if choice == 2:
        return round((current_temp * 9/5) + 32, 2)
        
print(temp_converter(67,1))


#-------------------------------------------------------------------------------------------------------

# Name: weather_forecast
# Purpose: Prints a weather forecast based on temperature + random rain %
# Inputs: temperature (float), temp_type_num (1 = F, 2 = C)
# Returns: None

import random

def weather_forecast(temperature, temp_type_num):
    rain_chance = random.randint(0, 100)
    if temp_type_num == 1:
        if temperature <= 40:
            forecast = "Cold, need winter jacket!"
        elif 40 < temperature < 65:
            forecast = "Cool, sweater weather!"
        elif 65 <= temperature < 82:
            forecast = "Perfect, very comfortable."
        else:
            forecast = "Too hot, don’t melt!"
        print(f"Today’s weather will be {forecast}")
    elif temp_type_num == 2:
        if temperature <= 4:
            forecast = "Cold, need winter jacket!"
        elif 4 < temperature < 18.5:
            forecast = "Cool, sweater weather!"
        elif 18.5 <= temperature < 27.8:
            forecast = "Perfect, very comfortable."
        else:
            forecast = "Too hot, don’t melt!"
        print(f"Today’s weather will be {forecast}")


weather_forecast(67,1)

#------------------------------------------------------------------------------------
#Name: safe_to_integer
#Purpose: to make sure an input is an integer
#Inputs: depends
#Returns: True or False

def safe_to_integer(testInput):
    try:
        int(testInput)
        return True
    except:
        return False

#Name: check_prime
#Purpose: Determines whether an integer is a prime number
#Inputs: Integer
#Outputs: Boolean

def check_prime(integer):
    if integer < 2:
        return False
    elif integer == 2:
        return True
    elif (integer % 2) == 0:
        return False
    else:
        return True

#Name: create_prime_factors
#Purpose: Takes an integer and gives a list of prime factors of the number
#Inputs: one integer
#Outputs: factors_list[]

def create_prime_factors(integer):
    factors_list = []
    while integer % 2 == 0:
        factors_list.append(integer)
        integer = integer//2
    odd_check = 3
    while odd_check * odd_check <= integer:
        while integer % 1 == 0:
            factors_list.append(integer)
            integer = integer//odd_check
        odd_check += 2
    return factors_list()
#------------------------------------------------------------------------------------------------
# code for weather forecast

#Name: weather_forecast
#Purpose: It takes in a temperature and a choice and prints the weather forecast
#Inputs: temperature(int), temp_type_num(int(1 or 2))
#Outputs: None

def weather_forecast(temperature, temp_type_num):
    if temp_type_num == 1:
        temperature = temp_converter(temperature,2)
        if temperature <= 40:
            rain_chance = random.randint(1,100)
            print(f"Today's weather will be cold, need winter jacket with a {rain_chance}% chance of rain.")
        elif (temperature > 40) and (temperature < 65):
            rain_chance = random.randint(1,100)
            print(f"Today's weather will be cool, sweater weather with a {rain_chance}% chance of rain.")
        elif (temperature >= 65) and (temperature < 82):
            rain_chance = random.randint(1,100)
            print(f"Today's weather will be perfect, very comfortable with a {rain_chance}% chance of rain.")
        elif temperature >= 82:
            rain_chance = random.randint(1,100)
            print(f"Today's weather will be too hot, don't melt with a {rain_chance}% chance of rain.")
    elif temp_type_num == 2:
        temperature = temp_converter(temperature,1)
        if temperature <= 4:
            rain_chance = random.randint(1,100)
            print(f"Today's weather will be cold, need winter jacket with a {rain_chance}% chance of rain.")
        elif (temperature > 4) and (temperature < 18.5):
            rain_chance = random.randint(1,100)
            print(f"Today's weather will be cool, sweater weather with a {rain_chance}% chance of rain.")
        elif (temperature >= 18.5) and (temperature <= 27.8):
            rain_chance = random.randint(1,100)
            print(f"Today's weather will be perfect, very comfortable with a {rain_chance}% chance of rain.")
        elif temperature >= 27.8:
            rain_chance = random.randint(1,100)
            print(f"Today's weather will be too hot, don't melt with a {rain_chance}% chance of rain.")

temp_loop = True


##while temp_loop == True:
##    temp_conversion = input("this is the weather forecast. Would you like to convert from \n1) Fahrenheit to Celsius or \n2) Celsius to Fahrenheit?")
##    if safe_to_integer(temp_conversion) == False:
##        print("Please enter an integer.")
##        continue
##    temp_conversion = int(temp_conversion)
##    current_temp = input("What is the temperature")
##    if safe_to_integer(current_temp) == False:
##        print("Please enter an integer.")
##        continue
##    current_temp = int(current_temp)
##    new_temp = temp_converter(current_temp,temp_conversion)
##    if temp_conversion == 1:
##        print(f"It is {new_temp} degrees Celsius.")
##    elif temp_conversion == 2:
##        print(f"It is {new_temp} degrees Fahrenheit.")
##    print(weather_forecast(new_temp, temp_conversion))
##    go_again = input("Do you want to try again?(Y/N)")
##    if go_again == "N":
##        temp_loop = False
#------------------------------------------------------------------------------------
#Name: safe_to_integer
#Purpose:an input is an integer
#Inputs:varies
#Returns: True or False

def safe_to_integer(testInput):
    try:
        int(testInput)
        return True
    except:
        return False

#Name: check_prime
#Purpose: to say if an integer is a prime number
#Inputs: Integer
#Outputs: Boolean

def check_prime(integer):
    if integer < 2:
        return False
    elif integer == 2:
        return True
    elif (integer % 2) == 0:
        return False
    else:
        return True

#Name: create_prime_factors
#Purpose: Takes an integer and gives a list of prime factors of the number
#Inputs: one integer
#Outputs: factors_list[]

def create_prime_factors(integer):
    factors_list = []
    while integer % 2 == 0:
        factors_list.append(integer)
        integer = integer//2
    odd_check = 3
    while odd_check * odd_check <= integer:
        while integer % 1 == 0:
            factors_list.append(integer)
            integer = integer//odd_check
        odd_check += 2
    return factors_list()
#------------------------------------------------------------------------------------------------
user_int = False


while safe_to_integer(user_int) == False:
    user_int = input("Give me an integer.")

user_int = input("Give me an integer.")
user_int = int(user_int)
which_answer = input("Do you want to: \n1) Just check to see whether the number is prime or \n2) give the full prime factorization of the number.")
if which_answer == "1":
    user_int = int(user_int)
    if check_prime(user_int) == False:
        print("Your number is not prime")
    elif check_prime(user_int) == True:
        print("Your number is prime!")
elif which_answer == "2":
    print("The list of prime factors of your number are ", create_prime_factors(user_int))

#print(quad_solve(2,-3,-9))
#print(new_temperature)
