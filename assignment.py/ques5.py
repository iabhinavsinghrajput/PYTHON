'''
x = [1,2,3,4,5]
y = x
y[0] = 100
print(x)
'''
n=int(input('how many time code run:='))
for i in range(0,n):
 import calendar
 i = int(input('Enter the year:='))
 j= int(input('Enter the month:='))
 
 print(calendar.month(i,j))
