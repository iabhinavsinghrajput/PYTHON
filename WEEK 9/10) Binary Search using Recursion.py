'''code for binary search,using recursion'''

def rbinarysearch(L,K,begin,end):
    '''This will recursively compute binary search'''
    #if begin and end are the same, then we need to
    #just check L[begin]
    if (begin==end):
        if(L[begin]==K):
            return 1
        else:
            return 0
    #if begin and end are consecutive, then check them
    #individually
    if (end-begin==1):
        if(L[begin]==K) or (L[end]==K):
            return 1
        else:
            return 0
    #if end-begin>1
    if (end-begin>1):
        #compute the middle element
        mid = (end+begin)//2
        if (L[mid]>K):
            #discard the right and retain the left.
            end = mid-1
        if (L[mid]<K):
            #discard the left and retain right.
            begin = mid+1
        if (L[mid]==K):
            return 1
    if (end-begin<0):
        return 0

    return rbinarysearch(L,K,begin,end)

L = list(range(100*100*100))
print(rbinarysearch(L,40,15,50))
           

import time
a = time.time();print(rbinarysearch(L,10009999999,15,100000));b = time.time();print(b-a)