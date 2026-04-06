#Find out the minimum most element in the list l
#Append that a new list x.
#Remove the minimum most element in the list l.
'''
Find out the minimum most element in the list l

'''
def min_list(l):
    mini=l[0]
    for i in range(len(l)):
        if (l[i]<mini):
            mini=l[i]
    return mini
def obvious_sort(l):
    x=[]
    while(len(l)>0):
        mini=min_list(l)
        x.append(mini)
        l.remove(mini)
    return x
l=[100,34,23,91,45,87,234,78]
print(obvious_sort(l))            