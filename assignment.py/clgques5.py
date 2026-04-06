'''Program Using Dictionary
1.	Write a Python script to sort (ascending and descending) a dictionary by value.
2.	Write a Python script to add a key to a dictionary.
3.	Write a Python script to concatenate the following dictionaries to create a new one.
4.	Sample Dictionary :
dic1={1:10, 2:20}
dic2={3:30, 4:40}
dic3={5:50,6:60}
Expected Result : {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
5.	Write a Python script to check whether a given key already exists in a dictionary.
6.	Write a Python script to merge two Python dictionaries.
7.	Write a Python program to sum all the items in a dictionary.
8.	Write a Python program to sort a given dictionary by key.
9.	 Write a Python program to get the maximum and minimum values of a dictionary.'''

#1)...............
d = { 1:30 , 2:20 , 3:40 }
my_dict = dict(sorted(d.items(),key=lambda item:item[1]))
print("Input Dictionary (in ascending order):", my_dict)

#2)..................
d = {"name": "John", "age": '30'}
new_key=input()
new_value=input()
d[new_key]=new_value
print('updated dictionary',d)

#3,4)...............
dic1={1:10, 2:20}
dic2={3:30, 4:40}
dic3={5:50,6:60}
new_dict = {**dic1 , **dic2 , **dic3}
print(new_dict)

#5)..................
d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
d1 = int(input())
if d1 in d:
    print('given key already exists in a dictionary')
else:
    print('given key not exists in a dictionary')

#6).................
dic1={1:10, 2:20}
dic2={3:30, 4:40}
new_dic={**dic1,**dic2}
print(new_dic)

#7)..............
d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
d1= sum(d.values())
d2 = sum(d.keys())
total = d1+d2
print('sum of values=>',d1)
print('sum of keys=>',d2)
print('sum of all items=>' ,total)

#8)...............
d = {1: 30, 3: 20,2: 40}
my_dict = dict(sorted(d.items()))
print("Input Dictionary (in ascending order by key):", my_dict)
#9)...............
d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
print('minimum values=>' ,min(d.values()))
print('maximum values=>' ,max(d.values()))








