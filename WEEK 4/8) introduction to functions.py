
#1):-
def add(a , b):
    ans = a + b
    return ans
a = int(input('enter the first number:='))
b = int(input('enter the second number:='))
print('sum of two number is:=', add(a , b))

#2):-
def discount(cost , d):
    ans = cost - (cost * (d/100))
    return ans
a = int(input('Enter the cost price:='))
k = int(input('Enter the discount:='))
print('The final discount is:=',discount(a ,k))