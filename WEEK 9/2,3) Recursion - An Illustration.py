'''
n = 10
ans = 0
for i in range(n):
    print(i+1)
    ans = ans+(i+1)
print('\n',ans)    
'''
# Recursion in python:-
def sum(n):
    if (n==1):
        return 1
    else:
        return sum(n-1)+n 
#Verified    
print(sum(10))    
 
#find factorial:-
def fact(n):
    if (n==1):
        return 1
    else:
        return fact(n-1)*n 
print(fact(3))    

 