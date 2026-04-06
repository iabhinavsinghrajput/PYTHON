#1) LAMBDA FUNCTION:-
'''def add(x , y):
    return x + y
def sub(x , y):
    return x - y
    '''
#Instead these function we can use "LAMBDA" function.
'''
add = lambda x , y : x + y
sub = lambda x ,y : x-y
print(add(10 , 15))
print(sub(15 , 10))
print(type(add))
'''
#2) ENUMERATE FUNCTION:-
'''
fruits=["mango","apple","banana","orange","pineapple","watermelon","guava","kiwi"]

for fruit in fruits:
    print(fruit)
for i in range(len(fruits)):
    print(i , fruits[i])
    '''
#Instead these function we can use "ENUMERATE" function for better showing...!
'''for fruit in enumerate(fruits):
    print(fruit)'''

#3) ZIP FUNCTION:-
'''
fruits=["mango","apple","banana","orange","pineapple","watermelon","guava","kiwi"]
size = [5 , 5 , 6 , 6 , 9 , 10 , 5 , 4]
print(zip(fruits,size))
print(list(zip(fruits,size)))
print(dict(zip(fruits,size)))
'''
#4) MAP FUNCTION:-
'''a = [10,20,30,40,50,60]
b = [5,10,15,20,25,30]'''
#Here we can use a[0]-b[1] but we cannot use c=a-b but by using map function we can use it.
 #i) MAP FUNCTION:-
'''def sub(x , y):
    return x-y
c = map(sub , a , b)
print(c)
print(list(c))
'''
 #d = a+1
'''def incr(x):
    return x + 1
d = map(incr,a)
print(d)
print(list(d))'''

 #ii) MAP - FILTER FUNCTION:-
'''
import math
a = [25,-16,100,81,-121] #for finding sqrt of these following numbers , we can use MAP - 'FILTER' function for avoiding these negative number.
def square_root(n):
    return math.sqrt(n)
def is_positive(n):
    if n > 0:
        return n
c = map(square_root , filter(is_positive,a))
print(list(c))
'''