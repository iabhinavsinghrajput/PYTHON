'''p = open('oldfile.txt','r')
x = p.read()
print(x)
print(type(x))
'''
f = open('oldfile.txt','r')
flag = 0
s = '0'
while(s!=''):
    s = f.readline()
    if (s!=''):
        n = int(s)
        if( n==9661539729):
            print("THE NUMBER WAS FOUND")
            flag=1
            break
if (flag==0):
    print("THE NUMBER WAS NOTTTTT FOUND")        

