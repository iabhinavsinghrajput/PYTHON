#1st operator:-
l1=[2,3,4]
l2=[5,6,7]
l12=l1+l2
l21=l2+l1
print(l12,l21)
#2nd operator:-
l1=[0]*4
print(l1)
l2=[1,2]*2
print(l2)
#3rd operator:-
l1=[1,2,3]
l2=[1,2,3]
l3=[1,3,2]
print(l1==l2)
print(l1==l3)
print(l1<l3)
#replace....:-(string does not support this method)
l=[1,2,3]
print(l)
l[2]=4
print(l)
#' = ':-
#(for int)
x=5
y=x
x=10
print(x,y) #(here two different memory locations in the computer system both has 5 as value
#in it, but the names given to both these memory locations are different x for first and y
#for second one.)
#FOR LIST:--
l4=[1,2,3]
l5=l4
l4[0]=100
print(l4,l5) #l4 is equal to l5, instead of creating a new memory location, computer simply
#adds one more name to that same memory location which was created earlier
#Which means after executing this particular line, computer still has only one memory location
#where these values are stored.
#And because of this, l4 as well as l5 both variables are printing the same value.

#{CREATE SEPARATE COPY IN LIST}
l1=[1,2,3]
l2=list(l1)
l3=l1[:]
l4=l1.copy()
l2[0]=100
l3[1]=200
l4[2]=300
print(l1,l2,l3,l4)
#.......:--
l1=[1,2,3]
l2=list(l1)
l3=l1[:]
l4=l1.copy()
l5=l1
print(l1 is l2)
print(l1 is l3)
print(l1 is l4)
print(l1 is l5)

#0000:-
def add(x):
    x=x+1
    return x
x=5
print(add(x))
print(x)

#00:-
def add(x):
    x.append(1)
    return x
x=[5]
print(add(x))
print(x) #If the function argument is of mutable type then it is called by reference.
#Otherwise, it is called by value.
#That is why in case of lists, it is called by reference, whereas in case of integer,
#it was called by value.

l=[2,3,4]
print(l)

l.append(5)
print(l)

l.remove(3)#(in remove we enter value)
print(l)

x=l.copy()
print(x,l)

l.insert(2,9)
print(l)

l.pop(0)#(in pop we enter index )
print(l)
#lklklk:===
l=[3,8,5,0,1,9]
l.sort()
print(l)
l.reverse()
print(l)
