##############################Imports##############################

from random import randint

##############################Variables##############################

Anchorman = True
Euchlid = True

##############################FUNctions##############################


# Name: quad_solve
# Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and
#   returns the result. Uses the quadratic formula:
#      -b +/- sqrt(b^2 - 4ac)
#  x=  ----------------------
#               2a
# Input(s): a, b, and c (floats) <- you may assume user will enter floats
# Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic rounded to the hundredths place.)
def quad_solve(a, b, c):
    possolve = ((-b +((b**2-(4*a*c))**0.5))/(2*a))
    negsolve = ((-b -((b**2-(4*a*c))**0.5))/(2*a))
    try:
        possolve = ((possolve*100)//1)/100
        negsolve = ((negsolve*100)//1)/100
        solutions_list = [possolve,negsolve]
        return solutions_list
    except:
        return "not real"

# Name: temp_converter
# Purpose: Takes a celius temperature and converts it into farenheit, or vice versa
# Input(s): current_temp (float), choice (int) <- you may assume the user will enter correct values
# Return(s): new_temp The new converted temperature

def temp_converter(current_temp, choice):
    if choice == 2:
        new_temp = (current_temp-32)*(5/9)
    elif choice == 1:
        new_temp = (current_temp*1.8)+32
    return new_temp

# Name: weather_forecast
# Purpose: Takes in a temperature and prints the weather forecast based off it
# Input(s): temperature (float), temp_type_num (int) <- you may assume the user will enter correct values
# Return(s): nothing

def weather_forecast(temperature, temp_type_num):
    print("The weather today will be...")
    if temp_type_num == 2:
        if temperature<=40:
            print("Cold, need winter jacket!")
        elif temperature<65:
            print("Cool, sweater weather!")
        elif temperature<82:
            print("Perfect, very comfortable.")
        else:
            print("Too hot, don’t melt!")
    elif temp_type_num == 1:
        if temperature<=4:
            print("Cold, need winter jacket!")
        elif temperature<18.5:
            print("Cool, sweater weather!")
        elif temperature<27.8:
            print("Perfect, very comfortable.")
        else:
            print("Too hot, don’t melt!")
    rainchance = randint(1,100)
    print("There will also be a",rainchance,"percent chance of rain today!")

# Name: check_prime
# Purpose: Takes in a integer and returns if it is a prime number or not
# Input(s): inptnum (int)
# Return(s): True/False

def check_prime(inptnum):
    if inptnum <= 1:
        return False
    else:
        for x in range(2, int(inptnum**0.5)+1):
            while inptnum % x == 0:
                return False
    return True

# Name: create_prime_factors


def create_prime_factors(prnum):
    x=2
    factors = []
    while x*x<=prnum:
        if prnum%x==0 and check_prime(x)==True:
            factors.append(x)
        x=x+1
    return factors
##############################Main Code##############################

while Anchorman == True:
    print("\nWelcome to the weather forecast. Would you like to convert from:\n\n[1] Celsius to Farenheit\nOR\n[2] Farenheit to Celsius\n\nMake your selection by entering '1' or '2' ")
    userchoice = int(input("Selection: "))
    if userchoice == 1:
        print("Great choice! How many degrees is it in celsius?")
        tempnumb = float(input("Selection: "))
        print("It is",temp_converter(tempnumb,userchoice),"degrees in farenheit.")
        weather_forecast(tempnumb, userchoice)
    elif userchoice == 2:
        print("Great choice! How many degrees is it in farenheit?")
        tempnumb = float(input("Selection: "))
        print("It is",temp_converter(tempnumb,userchoice),"degrees in celsius.")
        weather_forecast(tempnumb, userchoice)
    cont = input("\nEnter 'y' if you would like to get another forecast ")
    if cont != 'y':
        Anchorman = False


while Euchlid == True:
    inptnum = input("\nPlease enter an integer: ")
    try:
        inptnum = int(inptnum)
        print("Would you like to:\n[1] Just check if the number is prime\nOR\n[2] Give the full prime factorization of the number\nEnter '1' or '2' to make your choice")
        primechoice = input("Selection: ")
        if check_prime(inptnum) == True:
            print("Thats a good ol' prime number!")
        else:
            print("Thats definitely not a prime number")
        if primechoice == '2':
            print("These are all the prime factors of your number:",create_prime_factors(inptnum))
        Euchlid = False
    except:
        print("OOPS! Thats not an integer... lets try again")

