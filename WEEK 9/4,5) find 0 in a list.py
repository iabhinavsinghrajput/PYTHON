def check0(L):
    if (len(L)==0):
        return 0
    if (L[0]==0):
        # if the first element is 'zero' then return 1
        return 1
    else:
        return check0(L[1:len(L)])
ans = check0([1,3,4,5,6,7,0])
print(ans)    