'''Program Using Function
1.	Write a Python function to find the maximum of three numbers.
2.	Write a Python program to reverse a string.
3.	Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
4.	Write a Python function that accepts a string and counts the number of upper and lower case letters.
Sample String : 'The quick Brow Fox'
5.	Write a Python function to check whether a number is "Perfect" or not. (Example : The first perfect number is 6, because 1, 2, and 3 are its proper positive divisors, and 1 + 2 + 3 = 6. Equivalently, the number 6 is equal to half the sum of all its positive divisors: ( 1 + 2 + 3 + 6 ) / 2 = 6. The next perfect number is 28 = 1 + 2 + 4 + 7 + 14. This is followed by the perfect numbers 496 and 8128.)
6.	Write a  Python function that checks whether a passed string is a palindrome or not.'''

#1)............................:----
'''def find_max(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
a = int(input('enter 1st no.=>'))
b = int(input('enter 2nd no.=>'))
c = int(input('enter 3rd no.=>'))
print(find_max(a,b,c))'''

#2).................:------------
'''def reverse_string(s):
    return s[::-1]
s = input('Enter string:-')
print(reverse_string(s))'''
#3)....................:------------
'''def fact(n):
    if (n==0):
        return 1
    elif (n==1):
        return 1
    else:
        return fact(n-1)*n
n=int(input())    
print(fact(n)) '''  

#4)......................:-----------
'''def count_case(s):
    lower_count = 0
    upper_count = 0
    for char in s:
        if char.isupper():
            upper_count+=1
        elif char.islower():
            lower_count+=1
    return lower_count,upper_count
s = input('Enter string:=> ')
lower,upper = count_case(s)
print("upper case latters:=>",upper)
print('lower case letters:=>',lower) '''

#5).............................:----
'''
def is_perfect(num):
    if num <= 0:
        return False
    sum = 0
    for i in range(1,num):
        if num % i == 0:
               sum+=i
    return sum==num
num= int(input('Enter number:=> '))
if is_perfect(num):
    print(f'{num} is perfect number')
else:
    print(f'{num} is not perfect number')'''
                 
#6).......................:--------
'''
def is_palindrome(string):
    string = string.replace(" ",'').lower()
    if string == string[::-1]:
        return True
    else:
        return False
string = input('Enter string:=> ')
if is_palindrome(string):
    print(f'{string} is palindrome')
else:
     print(f'{string} is not palindrome')
    '''        
        

