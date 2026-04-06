#1) 
'''
n= 5
for i in range(n):
    for j in range(i+1):
        print('A',end=' ')
    print()    
#2)

n= 5
p = 65
for i in range(n):
    for j in range(i+1):
        print(chr(p),end=' ')
    p+=1    
    print()     
#3)

n= 5
p = 69
for i in range(n):
    for j in range(i+1):
        print(chr(p),end=' ')
    p-=1    
    print() '''
#4)

n = 5
p = 69
for i in range(n):
    for j in range(i+1):
        print(' ',end=' ')
    for j in range(i,n):
        print(chr(p),end=' ')
    for j in range(i,n-1):
        print(chr(p),end=' ')
    p = p-1    
    print()   
#5)
'''
n = 5
for i in range(n):
    p = 69
    for j in range(n-i-1):
        print(' ',end='')
    for j in range(i+1):    
        print(chr(p),end=' ')
        p = p-1    
    print()    
    '''
#6)
n = 5
for i in range(n):
    p = 65
    for j in range(n-i-1):
        print(' ',end='')
    for j in range(i+1):
        print(chr(p),end=' ')
        p = p+1
    print()        