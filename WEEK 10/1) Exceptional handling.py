'''
a = int(input('enter a = '))
b = int(input('enter b = '))
try:
    f = open('abc.txt','r')
    c = a / b 
    print(c)
    #print(c)
    #print(d)
    #f = open('abc.txt','w')
    

except ZeroDivisionError:
    print('Invalid input, divisor can not be zero')
#except NameError:
    #print('variable not defined') 
#except FileNotFoundError:
    #print('Invalid file name.please check again')       
except:
    print('something went wrong!')  
finally:
    f.close()
    print('From finally block')  
    '''  

''' USER DEFINED EXCEPTION'''
A = int(input())
if A < 18:
    raise Exception('you are underage,can not vote')      