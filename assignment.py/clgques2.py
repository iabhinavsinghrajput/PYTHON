# Python Program to Find the Factorial of a Number:-
'''
def factorial(n):
    if n < 0:
        return 'Error' 
    elif n==0:
        return '1'
    else:
        fact = 1
        for i in range(1,n+1):
            fact = fact*i 
        return fact    
n = int(input())
print(factorial(n))    
'''
# Python Program to Convert Celsius To Fahrenheit:-
'''
celsius = float(input('Enter the temperature in celsius:-'))
fahrenheit = (celsius * (9/5))+32

print(f"{celsius}°C is equal to {fahrenheit}°F")

'''
# Python Program to Check Whether a String is Palindrome or Not:-
'''
string = input("Enter string:-")
string = string.replace(" ",'').lower()
if string == string[::-1]:
    print("given string is palindrome")
else:
    print("given string is not palindrome")    
'''
# Python Program to Find Armstrong Number:-
'''
num = int(input())
sum_cubes = 0
for digit in str(num):
    sum_cubes = sum_cubes + (int(digit)**len(str(num)))
if num == sum_cubes:
    print('Armstrong number')
else:
    print('Not Armstrong')        
''' 
# Python Program to Make a Simple Calculator:-
'''
def calculator():
    print("SIMPLE CALCULATOR:-")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = int(input("Enter your choice (1/2/3/4):-"))
    num1 = float(input('enter first number:-'))
    num2 = float(input('enter second number:-'))
    if choice == 1:
        print(num1+num2)
    elif choice == 2:
        print(num1 - num2)
    elif choice == 3:
        print(num1 * num2)
    elif choice == 4:
        if num2!=0:
           print(num1/num2)
        else :
            print('error!')
    else:
        print('invalid choice')
calculator()                               
'''
# Python Program to Solve Quadratic Equation:-

import math

def solve_quadratic(a, b, c):
    # Calculate the discriminant
    D = b**2 - 4*a*c
    
    # Check if the discriminant is negative
    if D < 0:
        print("This equation has no real roots.")
    else:
        # Calculate the roots
        D = math.sqrt(D)
        root1 = (-b + D) / (2*a)
        root2 = (-b - D) / (2*a)
        
        # Print the roots
        print("root1 =", root1, "root2 =", root2)

a = float(input('Enter coefficient of x**2: '))
b = float(input('Enter coefficient of x: '))
c = float(input('Enter value of c: '))

solve_quadratic(a, b, c)

