#1):=
f = open('mytext.txt','w')
f.write('Abhinav ')
f.write('is ')
f.write('busy ')
f.write('right ')
f.write('now')
f.close()


x = open('mytext.txt','r')
s = x.read()
print(s)
print(type(s))
f.close()

#2):=

y = open('newfile.txt','w')
y.write('This is my 1st class ')
y.write('\n')
y.write('This is my 2nd class ')
y.close()
z = open('newfile.txt','r')
p = z.read()
print(p)
