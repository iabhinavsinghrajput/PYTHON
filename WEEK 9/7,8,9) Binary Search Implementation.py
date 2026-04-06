'''check if a given element k is present in list L or not ''' 
def obvious_search(L,K):
    for x in L:
        if x==K:
            return 1
    return 0
L = list(range(100000*100))
#print(L)
#print(obvious_search(L,100))
import time 
a = time.time();print(obvious_search(L,100000000));b = time.time();print(b-a)
#CODE VERIFIED.WORKING FINE.

''' A question: can we write a piece of code that searches for 
a given element in the list L faster than the obviuous algoritm 
given above :'''

def binary_search(H,k):
    '''This function is an alternative for the obvious search.it does
    exactly what is expected from the obvious from the obvious_search,but
    in an efficient way .This method is popularly called the binary  search.'''

    #we want shrink my list
    #we will do that using a while loop.

    begin = 0 #first element in H. H[0]
    end = len(H)-1 #the last element in H is in len(H).H[len(H)-1]

    #use a while loop to look at the list and keep halving it.
    while(end-begin > 1):
        #we will handle the case when the number of element is less than or equal to 1

        #compute the mid which is the mid point of begin to end.
        mid = (end+begin)//2
        #if mid is indeed k then we return true and stop the code.
        if (H[mid]==k):
            return 1
        
        #if the middle element is greater than k , then cut the right side and
        #retain the left side.
        if (H[mid]>k):
            end = mid-1

        #if the middle element is less than k , then cut the left side and
        #retain the right side.
        if (H[mid]<k):
            begin=mid+1
    #This is outside the while loop.if we are here,it means that we
    #haven't found the element. also, if we are here, it means that the
    #while condition is violated. which means end-begin is less than or
    #equal to 1.

    #if it is equal to 1, then there is exactly two elements
    if (H[begin]==k) or (H[end]==k) :
        return 1
    else:
        return 0
H = list(range(100000*100))

a = time.time();print(binary_search(H,100000000));b=time.time();print(b-a)
