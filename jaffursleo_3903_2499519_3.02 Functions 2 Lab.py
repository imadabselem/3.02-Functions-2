######Imports####
import random


######Define Variables####



########Define Functions####
##### Name: quad_solve
##### Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and
#####   returns the result. Uses the quadratic formula:
#####      -b +/- sqrt(b^2 - 4ac)
#####  x=  ----------------------
#####               2a
##### Input(s): a, b, and c (floats) <- you may assume user will enter floats
##### Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic rounded to the hundredths place.)
def quad_solve(a, b, c):
    solutions_list=[]
    discriminant=(b**2)-(4*a*c)
    if discriminant>=0:
        x1=(-b +(discriminant**0.5))/(2*a)
        x2=(-b -(discriminant**0.5))/(2*a)
        solutions_list.append(round(x1,2))
        solutions_list.append(round(x2,2))
        return solutions_list
    else:
        return "not real"
##
###Name: temp_converter
###Purpose: Convert temperature to fahrenheit or celcius (depending on what the user's option is)
###Inputs: current_temp, choice
###Returns: new_temp
def temp_converter(current_temp, choice):
    if choice==1:
        new_temp=(current_temp-32)*5/9
        return round(new_temp,2)
    elif choice==2:
        new_temp=(current_temp*9/5)+32
        return round(new_temp,2)
    else:
        print("Not valid answer")
##
###Name: weather_forecast
###Purpose: Tell the user the weather forecast
###Inputs: temperature, temp_type_num
###Returns: None
def weather_forecast(temperature, temp_type_num):
    if temp_type_num==1:
        temp_c=(temperature-32)*5/9
    else:
        temp_c=temperature
    if temp_c<=4:
        forecast="Cold, need winter jacket!"
    elif temp_c>4 and temp_c<18.5:
        forecast="Cool, sweater weather!"
    elif temp_c>=18.5 and temp_c<27.8:
        forecast="Perfect, very comfortable."
    else:
        forecast="Too hot, don't melt!"

    rain_chance=random.randint(1,100)
    print(f"Todays weather will be {forecast} There is a {rain_chance}% chance of rain.")

# Name: check_prime
# Purpose: Determine if a given integer is a prime number
# Inputs: num
# Returns: True/False 
def check_prime(num):
    if num<=1:
        return False
    div=2
    while div<num:
        if num%div==0:
            return False
        div=div+1
    return True

# Name: create_prime_factors
# Purpose: Return a list of all prime factors of the number user gives
# Inputs: num
# Returns: factors
def create_prime_factors(num):
    factors=[]
    div=2
    while num>1:
        if num%div==0:
            if check_prime(div):
                factors.append(div)
                num=num//div
            else:
                div=div+1
        else:
            div=div+1
    return factors

########Main Program####
a=float(input("Give me a number: "))
b=float(input("Give me a number: "))
c=float(input("Give me a number: "))
print(quad_solve(a, b, c))
print("Welcome to the weather forecast!")
running=True
while running:
    user_choice=input("Do you want to continue ('c') or quit ('q')?: ")
    if user_choice=='q' or user_choice=='Q':
        running=False
    elif user_choice=='c' or user_choice=='C':
        choice=int(input("Do you want to convert the temperature from F to C, or C to F ('1' or '2'): "))
        if choice==1:
            current_temp=float(input("Give me a temperature in Fahrenheit: "))
        else:
            current_temp=float(input("Give me a temperature in Celsius: "))
        converted_temp=temp_converter(current_temp, choice)
        print(f"It is {converted_temp} degrees Fahrenheit")
        if choice==1:
            weather_forecast(converted_temp,2)
        else:
            weather_forecast(converted_temp, 1)
    else:
        print("Not a valid option")
run_code=True
while run_code:
    prime_int=input("Give me an integer: ")
    try:
        num=int(prime_int)
        func_choice=input("Do you want to check if the number is prime or get prime factorization? ('1' or '2'): ")
        if func_choice=='1':
            if check_prime(num):
                print(num,"is a prime number")
            else:
                print(num,"is not a prime number")
        elif func_choice=='2':
            factors=create_prime_factors(num)
            print("The prime factors are",factors)
        else:
            print("Not a valid choice. Choose 1 or 2")
    except ValueError:
        print("Not a valid input. Try again.")



