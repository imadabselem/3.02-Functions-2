#Wes Jones# 
###1 Quadratic Equation Solver

# Name: quad_solve
# Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and
#   returns the result. Uses the quadratic formula:

#      -b +/- sqrt(b^2 - 4ac)
#  x=  ----------------------
#               2a
# Input(s): a, b, and c (floats) <- you may assume user will enter floats
# Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic
#rounded to the hundredths place.)

def quad_solve(a, b, c):
    x = (b**2) - (4*a*c)
    if x >= 0:
        solution_1 = ((-b - x**0.5)/(2*a))
        solution_2 = ((-b + x**0.5)/(2*a))
        solution_1 = round(solution_1,3)
        solution_2 = round(solution_2,3)
        return (solution_1 , solution_2)
    elif x < 0:
        return "Not real"
print(quad_solve(2,-3,-9))#This  returns [-1.50 , 3.00]
print(quad_solve(1,0,9))#This returns the string “not real”
print(quad_solve(1,-4,4))#This returns [2.00 , 2.00] or 2.00 depending upon how you want to write the code


###2 - Celsius Fahrenheit Conversion
#Name:Celcius_Fahrenheit_Convertion
#Purpose: Converts Celcius to Fahrenheit and Fahrenheit to Celcius.
#Input(s): Temperature int
#Returns: The temperatire in fahrenheit.

#Name:Weather_Prediction
#Purpose: Gives a description of the weather based on the input.
#Input(s): Temperature int
#Returns: A designated message for specific temperatures.


import random

def Celcius_Fahrenheit_Conversion(temp, choice):
    if choice == "C" or choice == "c":
        return  (temp - 32) * 5/9   
    elif choice == "F" or choice == "f":
        return temp * 9/5 + 32
    else:
        return "Invalid Choice."
def Weather_Prediction(temp, tempscale):

    rain_prediction = random.randint(0, 100)

    if tempscale == "F" or tempscale == "f":
        if temp <= 40:
            return "Cold, need winter jacket! With a " + str(rain_prediction) + "% chance of rain."
        elif temp > 40 and temp < 65:
            return "Cool, sweater weather"
        elif temp >= 65 and temp <82:
            return "Perfecct, very ccmfortable. With a " + str(rain_prediction) + "% chance of rain."
        else:
            return "Too hot, dont melt! With a " + str(rain_prediction) + "% chance of rain."

    elif tempscale == "C" or tempscale == "c":
        if temp <= 4:
            return "Cold, need winter jacket! With a " + str(rain_prediction) + "% chance of rain."      #not sure if I was suppossed to create a seperate def for the rain
        elif temp > 4 and temp < 18.5:
            return "Cool, sweater weather! With a " + str(rain_prediction) + "% chance of rain."
        elif 18.5 <= temp and temp < 27.8:
            return "Perfect, very comfortable With a " + str(rain_prediction) + "% chance of rain."
        else:
            return "Too hot, dont melt. With a " + str(rain_prediction) + "% chance of rain."
again = True
while again:
    choice = input("Welcome to the weather forecast!\n""1) Fahrenheit to Celsius\n2) Celsius to Fahrenheit\n""Type 'Quit' to exit. \nChoose C or F: )")
    if choice == "Quit" or choice == "quit" or choice == "QUIT":
        print("Have a nice Day!")
        again = False
    else:
        temp = float(input("Enter the temperature: "))
        result = Celcius_Fahrenheit_Conversion(temp, choice)
        print("Converted temperature:", result)
        prediction = Weather_Prediction(result, choice)
        print("Weather prediction:", prediction)
   

###3 - Check for Primes
#Name: check_prime
#Purpose: Determines whether the integer that it took in is a prime number.
#Input(s): integer input
#Returns: Whether the integer is a prime number or not through true being a prime and flase being not a prime.

###4 - Prime Factors
#Name: create_prime_factors
#Purpose: Returns a list of prime factors of the inputed number.
#Input(s): none
#Returns: A list of the prime factors

def check_prime(num):
    if num <= 1:
        return False
    integer = 2
    while integer * integer <= num:
        if num % integer == 0:
            return False
        integer += 1
    return True

def create_prime_factors(num):
    factorslist = []
    divisor = 2

    while num > 1:
        if num % divisor == 0 and check_prime(divisor):
            factorslist.append(divisor)
            num = num // divisor
        else:
            divisor += 1

    return factorslist
number = int(input("Enter an integer: "))

choice1 = int(input("Choose an option: \n1 - Check if the number is prime \n2 - Get the prime factorization"))


if choice1 == 1:
    if check_prime(number):
        print(number, "is a prime number")
    else:
        print(number, "is not a prime number.")  
elif choice1 == 2:
    print("The prime factors of", number, "are:", create_prime_factors(number))

else:
    print("Invalid choice. Try Again.")
    


