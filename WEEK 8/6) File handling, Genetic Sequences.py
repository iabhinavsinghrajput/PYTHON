f = open('text.txt','r')#9876543210

s = f.read(2)
print(s)#98

s= f.read(3)
print(s)#765
s = f.seek(4)
print(s)#4
s=f.read(1)
print(s)
s =f.read(2)
print(s)