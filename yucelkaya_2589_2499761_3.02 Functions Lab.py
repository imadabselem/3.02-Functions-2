#################Imports##############################
import random
#################Def functions########################

# Name: quad_solve
# Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and
#   returns the result. Uses the quadratic formula:
#      -b +/- sqrt(b^2 - 4ac)
#  x=  ----------------------
#               2a
# Input(s): a, b, and c (floats) <- you may assume user will enter floats
# Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic rounded to the hundredths place.)
def quad_solve(a,b,c):
    if b**2<4*a*c:
        return 'Not real'
    if b**2>=4*a*c:
        x_1=round((-b+(b**2-4*a*c)**0.5)/(2*a),2)
        x_2=round((-b-(b**2-4*a*c)**0.5)/(2*a),2)
        if x_1!=x_2:
            solution_list=[x_1, x_2]
            return solution_list
        elif x_1==x_2:
            solution_list=[x_1]
            return solution_list

#name: temp_converter
#purpose: convert temperatures from either celcius to farenheit or farenheit to celcius
#inputs: current_temp, choice (float)
#returns: converted temperature
def temp_converter(current_temp, choice):
    if choice==1:
        new_temp=round((current_temp-32)*5/9,2)
        return new_temp
    elif choice==2:
        new_temp=round(current_temp*9/5+32,2)
        return new_temp
    else:
        print('Invalid choice')

#name: weather_forecast
#purpose: takes in a temperature and utilizes temperature to predict clothing needed
#inputs: temperature, temp_type_num (float)
#return: none
def weather_forecast(temperature, temp_type_num):
    if temp_type_num==1:
        if temperature>=82:
            x=("too hot, don't melt")
        elif temperature<82 and temperature>=65:
            x=('perfect, very comfortable')
        elif temperature<65 and temperature>40:
            x=('cool, sweater weather')
        elif temperature<=40:
            x=('cold, need winter jacket')
    elif temp_type_num==2:
        if temperature>=27.8:
            x=("too hot, don't melt")
        elif temperature<27.8 and temperature>=18.5:
            x=('perfect, very comfortable')
        elif temperature<18.5 and temperature>4:
            x=('cool, sweater weather')
        elif temperature<=4:
            x=('cold, need winter jacket')
    y=random.randint(1,99)
    print(f"Today's weather will be {x}, with a {y}% chance of rain.")

#name: check_prime
#purpose: determines whether integer input is prime number, returns true if prime, false if not.
#inputs: prime (int)
#returns: true or falsedd
def check_prime(prime):
    prime_divisor=prime-1
    while prime_divisor>1:
        if prime%prime_divisor==0:
            return True
        prime_divisor-=1
    return False

#name: create_prime_factors
#purpose: list prime factors of a number
#inputs: number (int)
#return: list of prime factors

def create_prime_factors(number):
    factor_list=[1]
    if check_prime(number)==False:
        factor_list.append(number)
        return factor_list
    prime_divisor=number-1
    while prime_divisor>1:
        if number%prime_divisor==0:
            if check_prime(prime_divisor)==False:
                factor_list.append(prime_divisor)
        prime_divisor-=1
    return factor_list

#################variables#########################
a=0
b=0
c=0
d=0
e=0
################testing program#######################
print(quad_solve(2,-3,-9))
print(quad_solve(1,0,9))
print(quad_solve(1,-4,4))
print(temp_converter(80, 1))
weather_forecast(80, 1)
print(check_prime(10))
print(create_prime_factors(27))
##################main program#######################
while a!='3':
    a=input('''Welcome to the weather forercast! Which conversion:
1. Farenheit to Celcius
2. Celcius to Farenheit
(type the number 3 to quit)
''').lower()
    if a=='1':
        c='Farenheit'
        b=float(input(f'What is the current temperature in {c}\n'))
        a=int(a)
        d=temp_converter(b, a)
        if a=='1':
            e=2
        else:
            e=1
        print(weather_forecast(d,e))
    elif a=='2':
        c='Celcius'
        b=float(input(f'What is the current temperature in {c}\n'))
        a=int(a)
        d=temp_converter(b, a)
        if a=='1':
            e=2
        else:
            e=1
        print(weather_forecast(d,e))
    elif a=='3':
        print('Thank you for playing')


integer=input('Give me an integer')
try:
    int(integer)
except:
    integer=input('Try again')
user_choice=int(input('Would you like to check if the integer is prime or see the prime factorization? (type 1 for prime 2 for factorization)'))
if user_choice==1:
    print(f'''The integer is not prime:
{check_prime(int(integer))}''')
elif user_choice==2:
    print(f'''The prime factorization of the integer is {create_prime_factors(int(integer))}''')
