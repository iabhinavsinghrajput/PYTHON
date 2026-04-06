'''
Program Using Tuple
1.	Write a Python program to create a tuple.
2.	Write a Python program to create a tuple with different data types.
3.	Write a Python program to create a tuple of numbers and print one item.
4.	Write a Python program to add an item to a tuple.
5.	Write a Python program to convert a tuple to a string.
6.	 Write a Python program to get the 4th element from the last element of a tuple.
7.	Write a Python program to find repeated items in a tuple.
8.	Write a Python program to find repeated items in a tuple.
9.	 Write a Python program to convert a list to a tuple.'''

#1)..........
# Take input from the user to create a tuple
input_items = input("Enter items for the tuple, separated by commas: ")

# Split the input string into a list and convert it to a tuple
user_tuple = tuple(input_items.split(','))

# Print the created tuple
print("Created tuple:", user_tuple)


#2).........
mixed_tuple = (10, 3.14, 'Hello', True, [1, 2, 3], (4, 5, 6), {'a': 1, 'b': 2})
print("Mixed Tuple:", mixed_tuple)
def print_tuple_types(t):
    for item in t:
        print(f"Value: {item}, Type: {type(item)}")
print("Data types of each item in the tuple:")
print_tuple_types(mixed_tuple)

#3).......
t = (1,2,3,4)
n = int(input('Enter the index number=>'))
print(t[n])

#4)......
n = (10, 20, 30, 40, 50)
new_item = 60
n = n+ (new_item,)
print(n)


#5)............
t = (1,2,3,4)
n = str(t)
print(type(n),n)

#6)-------
n = (10, 20, 30, 40, 50, 60, 70, 80, 90)
print('4th element from the last element=>' ,n[-4])

#7).........
n = (10, 20, 30 , 10 ,20, 90, 10)
repeated_item = set()
for item in n:
    if n.count(item) > 1:
        repeated_item.add(item)
print('repeated items in a tuple=>' ,repeated_item) 

#8)...........
L = [10,20,30]
L = tuple(L)
print(type(L),L)      
        




























