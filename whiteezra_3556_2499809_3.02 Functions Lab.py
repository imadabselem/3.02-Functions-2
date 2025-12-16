import random
##### - Functions - #####

# Name: quad_solve
# Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and
#   returns the result. Uses the quadratic formula:
#      -b +/- sqrt(b^2 - 4ac)
#  x=  ----------------------
#               2a
# Input(s): a, b, and c (floats) <- you may assume user will enter floats
# Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic rounded to the hundredths place.)

def quad_solve(a, b, c):
    if (b**2)<(4*a*c) or a == 0:
        return "not real"
    else:
        x1 = (-b + (b**2 - 4*a*c)**(1/2))/(2*a)
        x2 = (-b - (b**2 - 4*a*c)**(1/2))/(2*a)
        round(x1,2)
        round(x2,2)
        return x1,x2
#Name: temp_converter
#Purpose: converts from celsius to farenheit or vice versa
#Input(s): 2 integer and float
#Return(s): temperature in selected unit

def temp_converter(choice, temp):
    if choice == 1:
        c = (temp - 32) * (5/9)
        return c
    elif choice == 2:
        c = (temp*9/5)+32
        return c
    else:
        return "invalid choice"

#Name: weather_forecast
#Purpose: prints weather advice
#Input(s): temperature, celsius/farenheit
#Return(s): None

def weather_forecast(temp, unit):
    if unit == 2:
        if temp <= 40:
            forecast = "Cold, need winter jacket!"
        elif 40 < temp < 65:
            forecast = "Cool, Sweater Weather!"
        elif 65 <= temp < 82:
            forecast = "perfect, very comfortable"
        elif temp <= 82:
            forecast = "Too hot, don't melt"
    elif unit == 1:
        if temp <= 4:
            forecast = "Cold, need winter jacket!"
        elif 4 < temp < 18.5:
            forecast = "Cool, Sweater Weather!"
        elif 18.5 <= temp < 27.8:
            forecast = "perfect, very comfortable"
        elif 27.8 <= temp:
            forecast = "Too hot, don't melt"
    rain = random.randint(1,100)
    print(f"Today's weather will be {forecast} with a {rain} chance of rain")

#Name: safe_to_integer
#purpose: Ensures input is integer
#input: varies   (type: varies)
#output True/False (type: boolean)

def safe_to_integer(test):
    try:
        int(test)
        return True
    except:
        return False

#Name: check_for_primes
#Purpose: checks if a number is prime
#Input(s): float or integer
#Output(s): True/False

def check_for_primes(num):
    divide = num - 1
    while divide > 1:
        if num % divide == 0:
            return False
        else:
            divide -= 1
    return True

#Name: create_prime_factors
#Purpose: creates prime factors for selected number
#Input(s): float/Int num
#Output(s) list of prime factors

def create_prime_factors(num):
    divide = 2
    factors = []
    while check_for_primes(num) == False and divide < num:
        if num%divide == 0:
            num = num/divide
            divide = 2
            if divide not in factors:
                factors.append(divide)
            
        elif num%divide != 0:
            divide += 1
    if check_for_primes(num):
        factors.append(int(num))
    return factors




##### - Main Program - #####

##a = float(input("Input a as a float"))
##b = float(input("Input b as a float"))
##c = float(input("Input c as a float"))
##x = quad_solve(a,b,c)
##print(x)
##
##choice = int(input("Intput 1 for F -> C or 2 for C -> F"))
##temp = float(input("Input Temperature to convert"))
##print(temp_converter(choice,temp))


# - weather

weather = True
while weather:
    convert = input("would you like to convert 1) Farenheit to Celsius or 2) Celsius to Farenheit type quit to exit").lower()
    if convert != 'quit':
        temp = float(input("What is the current Temperature"))
        temp = temp_converter(convert,temp)
        if convert == '1':
            unit = 'celsius'
        elif convert == '2':
            unit = 'Farenheit'
        print(f"It is {temp} degrees {unit}.")
        weather_forecast(temp,convert)
    else:
        weather = False

# - check for prime number
        
safe = False
while not safe:
    num = input("Give a number to check for prime")
    safe = safe_to_integer(num)
    if safe:
        num = float(num)
        prime = check_for_primes(num)
        if prime:
            print(f"{num} is a prime number")
        elif not prime:
            print(f"{num} is not a prime number")
    elif not safe:
        print("That wasn't a number try again")

# - prime factors

safe = False
while not safe:
    num = input("Give an integer that you want prime factors for")
    safe = safe_to_integer(num)
    while not safe:
        num = input("That Wasn't an integer try again")
        safe = safe_to_integer(num)
    if safe:
        num = int(num)
        choice = int(input("Do you want to check if that number is prime (Type '1') or find the prime factors (Type '2')"))
        if choice == 1:
            prime = check_for_prime(num)
            if prime:
                print(f"{num} is prime")
            elif not prime:
                print(f"{num} is not prime")
        elif choice == 2:
            factors = create_prime_factors(num)
            print(f"{num}'s prime factors are{factors}")
        else:
            print("invalid choice")
    

    
                 




