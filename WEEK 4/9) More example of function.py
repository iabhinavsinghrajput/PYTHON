#1)
def list_min(l):
    mini = l[0]
    for i in range(len(l)):
        if (l[i]<mini):
            mini=l[i]
    return mini
#2)
def list_max(l):
    maxi = l[0]
    for i in range(len(l)):
        if (l[i]>maxi):
            maxi=l[i]
    return maxi
#3)
def list_appendbefore(l,z):
    newl=[]
    for i in range(len(z)):
        newl.append(z[i])
    for i in range(len(l)):
        newl.append(l[i])
    return newl    
#4)
def list_appendend(l,z):
    newl=[]
    for i in range(len(l)):
        newl.append(l[i])
    for i in range(len(z)):
        newl.append(z[i])
    return newl                
#5)
def list_average(z):
    sum=0
    for i in range(len(z)):
        sum=sum+z[i]
    ans = sum/len(z)
    return ans     

l = [2,4,5,9,10,-4,3]
z = [1,6,7]
print(list_min(l))   
print(list_max(l))
print(list_appendbefore(l,z)) 
print(list_appendend(l,z))    
print(list_average(z))
