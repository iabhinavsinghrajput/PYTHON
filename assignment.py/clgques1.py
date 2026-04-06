#1) Python Program to Find the Largest Among Three Numbers
'''
a = int(input('Enter first number:='))
b = int(input('Enter second number:='))
c = int(input('Enter third number:='))
if a > b and a > c:
    print(a,'is greater number')
elif b > a and b > c:
    print(b,'is greater number')
else:
    print(c,'is greater number')    

    '''
#2)  Python Program to Check if a Number is Odd or Even
'''
p = int(input('how many times run the code:='))
for i in range(0,p):
 num = int(input('Enter a number:='))
 if num % 2 == 0:
    print(num,'is EVEN')
 else:
    print(num,'is ODD')        
    '''
#3)  Python Program to Check Prime Number
'''
n = int(input())
count = 0 
for i in range(1 , n+1): 
    if (n % i == 0):
        count += 1
if count == 2:
    print('prime no.')
else:
    print('not prime no.')     
    '''
#4) Python Program to Find the Sum of Natural Numbers
'''
t = int(input())
for i in range(t):
    n = int(input())
    d = (n*(n+1))//2
    print(d)
    '''
#5) Python Program to Find ASCII Value of Character
'''
char = input('enter latter:=>')
ascii_value = ord(char)
print(ascii_value)'''


#7) Python program to get the Fibonacci series between 0 to 50.
'''a, b = 0, 1
while a <= 50:
    print(a)
    a, b = b, a + b'''

#6) Python Program to Convert Decimal to Binary Using
n = int(input("Enter decimal number => "))
binary = ''
while (n>0):
    binary = str(n%2) + binary
    n = n//2
print("Binary form => ",binary)    
    