########################################IMPORTS#####################################################
import random
#########################################VARIABLES###################################################
user = 'null'
loop = True
###########################################FUNCTIONS#########################################

# Name: quad_solve
# Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and
#   returns the result. Uses the quadratic formula:
#      -b +/- sqrt(b^2 - 4ac)
#  x=  ----------------------
#               2a
# Input(s): a, b, and c (floats) <- you may assume user will enter floats
# Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic rounded to the hundredths place.)

def quad_solve(a, b, c):
    a = float(a)
    b = float(b)
    c = float(c)
    try:
        answer1=((-b)+((b**2-((4*a)*c))**0.5))/(2*a)
        answer2=((-b)-((b**2-((4*a)*c))**0.5))/(2*a)
        answer1= ((answer1*100)//1)/100
        answer2= ((answer2*100)//1)/100
        solutions_list=(answer1, answer2)
        return solutions_list
    except:
        print("Not real.")

#Name: temp_converter
#Purpose: takes in two arguments: current_temp and choice (which is either the value 1 for celcius or 2 for Fahrenheit). This function has ONE JOB. It performs the conversion based on the choice. The function returns the new temperature to be used later.
#Inputs: current_temp and choice
#Return: F or C depending 

def temp_converter(current_temp, choice):
    if choice == 1:
        C =(current_temp - 32)*(5/9)
        return C

    elif choice == 2:
        F = (current_temp*9/5)+32
        return F

#Name: weather_forecast
#Purpose: takes in a temperature and an identifier (ie, 1 for Celcius 2 for Fahrenheit) and prints the weather forecast.
#Inputs: temperature and temp_type_num
#Return: N/A

def weather_forecast(temperature, temp_type_num):
    if temp_type_num == 2:
        rainPercent = random.randint(1,100)
        if temperature <= 40:
            print(f"Today's weather will be cold, need a winter jacket! There is also a {rainPercent}% of rain.")
        elif temperature > 40 and temperature < 65:
            print(f"Today's weather will be cool, sweater weather! There is also a {rainPercent}% of rain.")
        elif temperature >= 65 and temperature < 82:
            print(f"Today's weather will be perfect, very comfortable. There is also a {rainPercent}% of rain.")
        elif temperature >= 82:
            print(f"Today's weather will be too hot, don’t melt! There is also a {rainPercent}% of rain.")
    elif temp_type_num == 1:
        rainPercent = random.randint(1,100)
        if temperature <= 4:
            print(f"Today's weather will be cold, need a winter jacket! There is also a {rainPercent}% of rain.")
        elif temperature > 4 and temperature < 18.5:
            print(f"Today's weather will be cool, sweater weather! There is also a {rainPercent}% of rain.")
        elif temperature >= 18.5 and temperature < 27.8:
            print(f"Today's weather will be perfect, very comfortable. There is also a {rainPercent}% of rain.")
        elif temperature >= 27.8:
            print(f"Today's weather will be too hot, don’t melt! There is also a {rainPercent}% of rain.")

#Name: check_prime
#Purpose: takes in an integer and determines whether the integer is a prime number. If the integer is a prime, the function returns True, if the integer is not prime, the function returns False.
#Inputs: num
#Return: True or False (boolean)

def check_prime(num):
    if num < 2:
        return False
    elif num == 2:
        return True
    elif num % 2 == 0:
        return False
    check = 3
    while check * check <= num:
        if num % check == 0:
            return False
        check += 2

    return True

#Name: create_prime_factors
#Purpose: takes in an integer and return a list of prime factors of the number.
#Inputs: num
#Return: factors (list)
def create_prime_factors(num):
    factors = []
    divisor = 2
    while num > 1:
        if num % divisor == 0:
            factors.append(divisor)
            num //= divisor
        else:
            divisor += 1

    return factors
######################################MAIN CODE##############################################
while user != 'quit':
    print("Welcome to the weather forecast! Would you like to convert from\n\n1)Fahrenheit to Celsius\n2)Celsius to Fahrenheit")
    user = input("Please make your selection. Type quit if you want to exit.\nUser Input: ")
    if user == '1':
        current_temp = input("Great! Please enter your temperature in Fahrenheit.\nUser Input: ")
        Temperature = temp_converter(int(current_temp), int(user))
        print(f"It is {Temperature} degrees Celcius.")
        weather_forecast(Temperature, int(user))
        user = 'quit'
while loop == True:
    try:
        num = int(input("Give me an integer: "))
        print("What do you want to do.\n1)See whether the integer is prime\n2)Be given the full prime factorization of the number.")
        choice = int(input("What is your choice: "))
        if choice == 1:
            print(f"The integer you inputted was a prime number: {check_prime(num)}")
            loop = False
        elif choice == 2:
            print(f"The full prime factorization of your number is {create_prime_factors(num)}")
            loop = False
        else:
            print("Please input a valid choice option.")

    except:
        print("Please input a valid option")
