'''Program Using List
1.	Write a Python program to sum all the items in a list.
2.	Write a Python program to multiply all the items in a list.
3.	Write a Python program to get the largest/smallest number from a list.
4.	Write a Python program to remove duplicates from a list.
5.	Write a Python program to check if a list is empty or not.
6.	Write a Python program to find the list of words that are longer than n from a given list of words.
7.	Write a Python program to calculate the difference between the two lists.'''

#1):..................
'''L = list(map(int,input().split()))
sum = 0
for i in L:
    sum+=i
print(sum)'''
#2)...................
'''L = [1, 2, 3,4,2]
multiply=1
for i in L:
    multiply*=i
print(multiply)  '''  
#3)...................
'''L = [1 , 2, 3]
largest=max(L)
smallest=min(L)
print('largest=> ',largest)
print('smallest=> ', smallest)'''
#4).......................
'''L=[3,4,2,4]
print(list(set(L)))'''
#5).....................
'''L=[1,2]
if len(L)==0:
    print('list is empty')
else:
    print('not empty')''' 
#6).....................
word_list=["apple", "banana", "cherry", "date", "elderberry"]
n= 5
longer_words = []
for word in word_list:
    if len(word) > n:
        longer_words.append(word)
print(longer_words)        
#7).....................
L1=[2,3,4]
L2 =[1,2,3]
print(list(set(L1)-set(L2)))
       







