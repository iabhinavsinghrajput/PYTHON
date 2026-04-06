# PROBLEM 1:- Write a python code using functions which calculates the number of upper case letters,lower case letters,total number of characters and number of words.
'''
n = int(input("NO. OF TEST CASE:-"))
for i in range(0,n):
 def count_uppercase(sentence):
    return sum(1 for char in sentence if char.isupper())
 def count_lowercase(sentence):
    return sum(1 for char in sentence if char.islower())
 def count_total_characters(sentence):
    return len(sentence)
 def count_total_words(sentence):
    return len(sentence.split())
 
 sentence = input("Enter a sentence:=")
 print("Number of upper case letters =>", count_uppercase(sentence))
 print("Number of lower case letters =>", count_lowercase(sentence))
 print("Total number of characters => ", count_total_characters(sentence))
 print("Total number of words => ", count_total_words(sentence))

 '''
# PROBLEM 2:- Write a python code using functions to calculate area and perimeter of cirlce and rectangle.

'''
pi = 22/7
def circle_area(r):
    return pi * (r ** 2)
def circle_perimeter(r):
    return 2 * pi * r
def rectangle_area(L,B):
    return L * B
def rectangle_perimeter(L,B):
    return 2 * (L + B)

while True:
    print("\n options")
    print("1. CIRCLE CALCULATIONS")
    print("2. RECTANGLE CALCULATIONS")
    print("3. EXIT")
    
    option = input("ENTER YOUR OPTION:=>")

    if option == "1":
        r = float(input("Enter the radius of cirlce:=>"))
        print("Area of circle:=>",circle_area(r))
        print("Perimeter of circle:=>",circle_perimeter(r))
    elif option == "2":
        L = float(input("Enter the length:=>"))
        B = float(input("Enter the breadth:=>"))
        print("Area of rectangle:=>",rectangle_area(L,B))
        print("Perimeter of rectangle:=>",rectangle_perimeter(L,B))
    elif option == "3" or option.upper() == "EXIT":
        print("Stopping execution")
        break
    else:
        print("Invalid options.try again!")    

        '''
# PROBLEM 3:- Write a python code using functions which checks whether the input coordinates form a triangle or not.
'''
import math
def calculate_distance(x1,y1,x2,y2):
    return math.sqrt((x2-x1)**2 + (y2-y1)**2)
def is_triangle(a , b , c):
    if a+b > c and b+c > a and a+c > b:
        return True
    else:
        return False
def check_coordinates(x1,y1,x2,y2,x3,y3):
    a = calculate_distance(x1,y1,x2,y2)
    b = calculate_distance(x2,y2,x3,y3)
    c = calculate_distance(x3,y3,x1,y1)
    if is_triangle(a,b,c):
        print("TRIANGLE")
    else:
        print("NOT TRIANGLE")
x1 = float(input("ENTER X1:=>"))
y1 = float(input("ENTER Y1:=>"))
x2 = float(input("ENTER X2:=>"))
y2 = float(input("ENTER Y2:=>"))
x3 = float(input("ENTER X3:=>"))
y3 = float(input("ENTER Y3:=>"))
check_coordinates(x1,y1,x2,y2,x3,y3)

'''