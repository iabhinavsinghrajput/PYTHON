t=1,2,3
print(t,type(t))
x,y,z=t
print(x,y,z)
#;;;;;;;;:-
x=5
y=6
x,y=y,x
print(x,y)
#;;;;--
l=[10]
print(l,type(l))
p=(10)
print(p,type(p))
#[[[[]]]]:--
r=([1,2],['a','b'])
r[0][0]=10 #(here,r[0] doesn't support becauseof this is tuple)
print(r)

