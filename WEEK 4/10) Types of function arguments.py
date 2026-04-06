#1)
def add(a,b,c):
    return (a+b-c)
print(add(20,10,40))
#2)
def add(d , p=20 , r=40):
    return (r - d + p)
print(add(10))
print(add(10,40))
print(add(20,p=10,r=50))

#3) Why output is none?
def add(d , p=20 , r=40):
    print((r - d + p))
print(add(10))
print(add(10,40))
print(add(20,p=10,r=50))
