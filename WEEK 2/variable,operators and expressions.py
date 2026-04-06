#1st code:--
ram_bank_balance=20000
shyam_bank_balance=40000
ram_loan=10000
shyam_loan=5000
net_income=ram_bank_balance+shyam_bank_balance
net_liability=ram_loan+shyam_loan
final_value=net_income-net_liability
print('so the family has',final_value)

#2nd code:--
a=10
b=12
c=(a+b)/2
d=c*2
e=d+2
f=e//5
print(c)
print(d)
print(e)
print(f)
print('c is of type',type(c))
print('d is of type',type(d))
print('e is of type',type(e))
print('f is of type',type(f))

#3rd code:--
count=0 
count+=1 #inplace of this we also write count=count+1 
count+=1 
print(count)

#4th code:--
_2count=2 
count=5
count*=1 
count+=1 
count-=1 
count//=2 
print(_2count)
print(count)

#5th code:--#'in operator'
print('alpha' in 'a variable name only contain alphanumeric character and underscore')
print('alpha' in ' a variable name must start with letter or the underscore character')
