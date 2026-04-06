'''
def myFunction1(x):
    x = x * 2
    print("value of x in function 1",x)#10
x = 5
print("value of x before function call",x)#5
myFunction1(x)
print("value of x after function call",x)#5

'''

def myfunction1():
    global x
    x = x * 2
    print("value of x in function 1",x)#10
def myfunction2():
    global x
    x = x * 3
    print("value of x in function 2",x)#30
x = 5
print("value of x before function call",x)#5
myfunction1()
myfunction2()
print("value of x after function call",x)#30