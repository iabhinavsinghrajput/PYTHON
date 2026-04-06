#SQUARE:-----------
n = 5
for i in range(n):
    for j in range(n):
        print('*',end=' ')
    print()    
print('1/n')     
#INCREASING TRIANGLE:--------
n = 6
for i in range(n):
    for j in range(i+1):
        print('*',end='')
    print()   
print('2/n') 
#DECREASING TRIANGLE:--------
n = 7
for i in range(n):
    for j in range(i,n):#also we write(n-i)
        print('*',end='')
    print()   
print('3/n') 

#RIGHT SIDED TRIANGLE:--------
n = 5
for i in range(n):
    for j in range(i,n):
        print('',end=' ')    
    for j in range(i+1):
        print('*',end='')    
    print()   
print('4/n') 

#RIGHT SIDED DOWNWARD TRIANGLE:-------
n = 5
for i in range(n):
    for j in range(i+1):
        print(' ',end=' ')
    for j in range(i,n):
        print('*',end=' ')
    print()    
print('5/n')   
#HILL PATTERN:---------
n = 5
for i in range(n):
    for j in range(i,n):
        print(' ',end=' ')
    for j in range(i):
        print('*',end=' ')
    for j in range(i+1):
        print('*',end=' ')  
    print()
print('6/n')     
             
#REVERSE HILL PATTTERN:-----
n = 5
for i in range(n):
    for j in range(i+1):
        print(' ',end=' ')
    for j in range(i,n):
        print('*',end=' ')
    for j in range(i,n-1):
        print('*',end=' ')
    print()  
print('7/n')     
#DIAMOND PATTERN:---------
n = 5
for i in range(n-1):
    for j in range(i,n):
        print(' ',end=' ')
    for j in range(i+1):
        print('*',end=' ')
    for j in range(i):
        print('*',end=' ')
    print()    
for i in range(n):
    for j in range(i+1):
        print(' ',end=' ')
    for j in range(i,n):
        print('*',end=' ')
    for j in range(i,n-1):
        print('*',end=' ')
    print()                                 
print('8/n') 
    
l =[1,1,1,1]
print(max(l))    
print(l.count(max(l)))
sum = 0
for i in range(len(l)):
    sum+=l[i]
print(sum)