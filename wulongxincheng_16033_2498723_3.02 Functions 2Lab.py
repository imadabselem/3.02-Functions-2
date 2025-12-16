def quad_solve(a, b, c):
    y=b**2 - 4*a*b
    if y<0:
        return"not real"
    x1=((-1*b)+((b**2 - (4*a*c))**0.5))/(2*a)
    x2=((-1*b)-((b**2 - (4*a*c))**0.5))/(2*a)
    return [x1,x2]

try:
    a=int(input("Enter a number"))
    b=int(input("Enter a number"))
    c=int(input("Enter a number"))
    print("solution",quad_solve(a, b, c))

except ValueError:
    print("You must enter numbers.")

import random
def tenp_converter(current_temp, choice):
                   if choice == 1:
                       return(current_temp-32)*5/9
                   elif choice == 2:
                       return current_temp*9/5+32
                   else:
                        return("None")
x=random.randint(1,100)
                             
try:
    choice=int(input("1 is F->C 2 is C->F Which one will you choose?"))
    current_temp=int(input("Enter the temperature you want to convert."))
    print(tenp_converter(current_temp, choice))
    if choice == 1 and current_temp<=40:
                       print(("Today’s weather will cold, need winter jacket!, very comfortable with a"),x,("% chance of rain."))
    elif choice == 1 and 40 < current_temp < 65:
                       print(("Today’s weather will cool, sweater weather! , very comfortable with a"),x,("% chance of rain."))
    elif choice == 1 and 65 <= current_temp < 82:
                       print(("Today’s weather perfect, very comfortable! , very comfortable with a"),x,("% chance of rain."))
    elif choice == 1 and 82 <= current_temp :
                       print(("Today’s weather Too hot, don’t melt! , very comfortable with a"),x,("% chance of rain."))

    if choice == 2 and current_temp<=4:
                       print(("Today’s weather will cold, need winter jacket!, very comfortable with a"),x,("% chance of rain."))
    elif choice == 2 and 4 < current_temp < 18.5:
                       print(("Today’s weather will cool, sweater weather! , very comfortable with a"),x,("% chance of rain."))
    elif choice == 2 and 18.5 <= current_temp < 27.5:
                       print(("Today’s weather perfect, very comfortable! , very comfortable with a"),x,("% chance of rain."))
    elif choice == 2 and 27.5 <= current_temp :
                       print(("Today’s weather Too hot, don’t melt! , very comfortable with a"),x,("% chance of rain."))

except ValueError:
    print("You must enter numbers.")

def check_prime(x):
    i=x-1
    while i!=1:
        if x%i==0:
            return False
        i=i-1
    return True
try:
    x=int(input("Give me a prime number"))
    print(check_prime(x))
except ValueError:
    print("You must enter numbers.")


def check_prime(x):
    i=x-1
    while i!=1:
        if x%i==0:
            return False
        i=i-1
    return True
def create_prime_factors(x):
    factors=[]
    i=x-1

    while i!=1:
        if x%i==0 and check_prime(i)==True :
            factors.append(i)
        i=i-1
    return(factors)
try:
    x=int(input("Give me a number"))
    print("The prime factors of this number are",create_prime_factors(x))
except ValueError:
    print("You must enter numbers.")

