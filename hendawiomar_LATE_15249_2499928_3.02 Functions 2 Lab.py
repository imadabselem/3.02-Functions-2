#Imports
import random
#Name: get_safe_int(Text)
#Purpose: Doesn't Stop Until A Valid Input Is Given
#Inputs: Varies (type: varies) should be text
#Returns: Number
def get_safe_int(Text):
    integer=False
    while integer==False:
        number = input(Text)
        try:
            number=int(number)
            return number
        except:
            integer=False
#Functions
#Name: temp_converter
#Purpose Converts From C To F and From F To C
#Inputs Current Tempature and a number repersenting which conversion to do
#Returns: Final Tempature
def temp_converter(current_temp, choice):
    if choice==1:
        final = round((current_temp-32)*(5/9),2)
        return final
    elif choice==2:
        final = round(current_temp*(9/5)+32,2)
        return final
# Name: quad_solve
# Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and
#   returns the result. Uses the quadratic formula:
#      -b +/- sqrt(b^2 - 4ac)
#  x=  ----------------------
#               2a
# Input(s): a, b, and c (floats) <- you may assume user will enter floats
# Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic rounded to the hundredths place.)
def quad_solve(a, b, c):
    if a==0:
        return "No solution"
    elif (b**2 - 4*a*c)<0:
        return "Not Real"
    else:
        prob1 = round((-b + (b**2 - 4*a*c)**0.5)/(2*a),2)
        prob2 = round((-b - (b**2 - 4*a*c)**0.5)/(2*a),2)
        return [prob1, prob2]
#Name: weather_forecast()
#Purpose Prints out what to wear based on current temp
#Inputs Current weather and conversion direction
#Returns None
def weather_forecast(tempature, temp_type_num):
    x=random.randint(1,100)
    if (temp_type_num==1 and tempature<=40) or (temp_type_num==2 and tempature<= 4):
        print(f"Cold, need winter jacket! also there is a {x} chance of rain")
    elif (temp_type_num==1 and tempature>40 and tempature<65) or (temp_type_num==2 and tempature>4 and tempature<18.5):
        print(f"Cool sweater weather also there is a {x} chance of rain")
    elif (temp_type_num==1 and tempature>=65 and tempature<82) or (temp_type_num==2 and tempature>=18.5 and tempature<27.8):
        print(f"perfect very comftorable also there is a {x} chance of rain")
    elif (temp_type_num==1 and tempature>=82) or (temp_type_num==2 and tempature>=27.2):
        print(f"Too hot, don't melt also there is a {x} chance of rain")
    else:
        print("Invalid Input")
#Name: check_prime
#Purpose: Checks if a number is prime or not.
#Inputs anything should be a string question though.
#Returns: True or False prime or not.
def check_prime(Text):
    number=get_safe_int(Text)
    divider=number-1
    while divider>1:
        if number%divider==0:
            return False
        divider-=1
    return True
#Name: create_prime_factors()
#Purpose makes a list of all the prime factors of a number
#Inputs perferably a question
#Returns List of all prime factors
def check_prime_factors(Text):
    prime_list=[]
    number=get_safe_int(Text)
    divider=number-1
    while divider>1:
        if number%divider==0:
            prime_factor=divider
            divider1=prime_factor-1
            while divider1>1:
                if prime_factor%divider1==0:
                    prime_factor=divider1
                divider1-=1
            prime_list.append(prime_factor)
        divider-=1
    if prime_list==[]:
        return "The number given has no prime factors"
    return prime_list
#Main
print(check_prime("Enter A Number And The Program Will Check If It Is Prime Or Not"))
print(check_prime_factors("Enter A Number And The Program Will give you all factors"))
user_input=0
play=True
while play==True:
    types=[' ','Fahrenheit', 'Celsius']
    conversion=get_safe_int('''Welcome to the weather forecast! Would you like to convert from 
    1) Fahrenheit to Celsius or 
    2) Celsius to Fahrenheit?
    ''')
    current_temp=get_safe_int(f"Great! Please enter your temperature in {types[conversion]}.")
    final=temp_converter(current_temp, conversion)
    if conversion==1:
        temp_type_num=2
    elif conversion==2:
        temp_type_num=1
    weather_forecast(final, temp_type_num)
    user_input+=1
    print(f"User input: {user_input}")
    again=input("Type quit if you wanna quit".lower())
    if again=='quit':
        play=False
