print('Travel from city A to city B')
Time=int(input('enter time'))
longer=int(input('define longer'))
if(Time>=longer):
    price=int(input('enter price'))
    Higher=int(input('define higher'))
    if(price>=Higher):
      print('Train')
    else:
      print('coach')
else:
    price=int(input('enter price'))
    Higher=int(input('define higher'))
    if(price>=Higher):
        print('Daytime flight')
    else:
        print('Red eye flight')
print('Arrive city B')            
          