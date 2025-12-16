### Name: quad_solve
### Purpose: Finds solutions to the equation ax^2 + bx + c = 0 and
###   returns the result. Uses the quadratic formula:
###      -b +/- sqrt(b^2 - 4ac)
###  x=  ----------------------
###               2a
### Input(s): a, b, and c (floats) <- you may assume user will enter floats
### Return(s): solutions_list(list) These are decimal values for the solutions to the quadratic rounded to the hundredths place.)
##def quad_solve(a,b,c): 
##        solutions_list=[]
##        x1=((-1.0*b)+((b**2.0)-((4.0*a)*c))**(0.5))/(2.0*a)
##        x2=((-1.0*b)-((b**2.0)-((4.0*a)*c))**(0.5))/(2.0*a)
##
##        if ('j' in str(x1)) or ('j' in str(x2)):
##            return("not real")
##        else:
##            x1=round(x1,2)
##            x2=round(x2,2)
##            solutions_list.append(x1)
##            solutions_list.append(x2)
##            return solutions_list
################################################################################################################################
#Name:temp_convert
#Purpose:convert from celcius to fahrenheit or fahrenheit to celcius
# Input(s):current_temp and choice
# Return(s):newTemp
def temp_converter(current_temp, choice):
    if choice==1:
        newTemp=(current_temp-32)*(5/9)
        return(newTemp)
    elif choice==2:
        newTemp=(current_temp*(9/5))+32
        return(newTemp)
##############################################################################################################################
#Name:weather_forecast
#Purpose:display weather forecast
# Input(s):temp and tempType
# Return(s): none
def weather_forecast(temp,tempType):
    import random
    x=random.randint(0,100)
    today="Today's weather will be "
    rain1=" with a "
    rain2="% chance of rain."
    if tempType==1:
        if temp<= 40:
            print(f"{today}cold, need winter jacket,{rain1}{x}{rain2}")
        elif temp<60:
            print(f"{today}cool, sweater weather,{rain1}{x}{rain2}")
        elif temp<82:
            print(f"{today}perfect, very comfortable,{rain1}{x}{rain2}")
        else:
            print(f"{today}too hot, don’t melt,{rain1}{x}{rain2}")
    elif tempType==2:
        if temp<= 4:
            print(f"{today}cold, need winter jacket,{rain1}{x}{rain2}")
        elif temp<18.5:
            print(f"{today}cool, sweater weather,{rain1}{x}{rain2}")
        elif temp<27.8:
            print(f"{today}perfect, very comfortable,{rain1}{x}{rain2}")
        else:
            print(f"{today}too hot, don’t melt,{rain1}{x}{rain2}")

##############################Main Program################################################
##choice=""
##while choice!="n":
##        tempForC=input("Would you like to convert to Fahrenheit or Celcius?(f or c)")
##        tempNum=int(input("What is the current tempature"))
##        if tempForC=="f":
##                weatherTemp=temp_converter(tempNum,2)
##                weather_forecast(weatherTemp,1)
##        elif tempForC=="c":
##                weatherTemp=temp_converter(tempNum,1)
##                weather_forecast(weatherTemp,2)
##
##        choice=input("Would you like to do it again?(y or n)")
##############################################################################################################################
#Name:check_prime()
#Purpose:determines if integer is prime
#Input(s):integer
#Return(s):true or false
def check_prime(num):
        if num<2:
                return False
        elif num==2:
                return True
        elif num%2==0:
                return False
        else:
                return True
##############################Main Program################################################
##Num=input("Please enter an integer: ")
##try:
##        Num/1
##except:
##        Num=int(input("Please enter an integer: "))
##output=check_prime(Num)
##if output==True:
##        print("Your number is a prime number.")
##elif output==False:
##        print("Your number is not a prime number.")
##############################################################################################################################
#Name:create_prime_factors()
#Purpose:determines integers prime factors
#Input(s):integer
#Return(s):list of prime factors
def create_prime_factors(number):
        factors=[]
        i=number-1
        while i>1:
                if number%i==0:
                        outPUT=check_prime(i)
                        if outPUT==True:
                                factors.append(i)
                        i=i-1
                else:
                        i=i-1
        return factors
##############################Main Program################################################
Num=input("Please enter an integer: ")
try:
        Num/1
except:
        Num=int(input("Please enter an integer: "))
choice=input("Would you like to just check to see whether the number is prime or state prime factors of the number?(p for prime and f for factors)")
if choice=="p":
        output=check_prime(Num)
        if output==True:
                print("Your number is a prime number.")
        elif output==False:
                print("Your number is not a prime number.")                                 
elif choice=="f":
        print(create_prime_factors(Num))
else:
        print("Not a valid input")




              
