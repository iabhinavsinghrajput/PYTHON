t=list(range(10))
r=set(range(10))
p=tuple(range(10))
print(t)
print(r)
print(p)
print("t is flexible but p isn't.we cannot add element in tuple(p)")

import string
print(string.ascii_letters)
print(string.ascii_lowercase)
print(string.ascii_uppercase)

s=string.ascii_letters
print(set(s))
alpha=tuple(s)
print(alpha)

'''print(p)
h=list(tuple(s))
print(h)'''


x="abhinav%$#@westbengal#*^&$india"
l=(list(x))
print(l)

r=[]
for w in l:
    if w in alpha:
        r.append(w)
print(r)        
k=list(range(10))
m=tuple(range(10))
print(k)
print(m)
print(k.__sizeof__())
print(m.__sizeof__())

print('WHEN WE ARE SURE OF THE LIST THAT WE ARE HANDLING AND WE ARE ALSO SURE THAT IT NEVER CHANGES THEN USE A TUPLE')