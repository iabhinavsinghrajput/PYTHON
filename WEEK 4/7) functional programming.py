#1) 
a=10
b=12
'''
if a<b :
    small=a
else:
    small=b
'''
small=a if a<b else b
print(small)        
#2)
t=9
'''
while t > 0:
    print(t)
    t-=1
'''
while t>0:print(t);t-=1
#3)
fruits=["mango","apple","banana","orange","pineapple","watermelon","guava","kiwi"]
''''
newList=[]
for fruit in fruits:
    if 'n' in fruit:
        newList.append(fruit.capitalize())
        '''
newList=[fruit.capitalize() for fruit in fruits if 'n' in fruit]
print(newList)