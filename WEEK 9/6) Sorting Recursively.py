def mini(L):
    '''find the minimum number in L '''
    mini = L[0]
    for x in L:
        if (x < mini):
            mini = x
    return mini        

def sort(L):
    if (L==[]) or (len(L)==1):
        return L 
    '''if the list is empty then nothing is sort '''
    m = mini(L)
    '''we assume minimum most element is m in list L'''
    L.remove(m)
    ''' and now we remove the m in list L'''
    return [m]+sort(L)
''' we recursively sort the smaller list'''
L = [2,4,6,1,9,10,67,23,11,32,89,65,100]
print(sort(L))