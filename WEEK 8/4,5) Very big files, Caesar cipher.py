''' This program considers an input file and encrypts it by using caesar
cipher. by that we mean , we shift the letters by 3 units. for examples,
a bescomes d, b becomes f and so on... w becomes z
, x becomes a, z becomes c'''

import string
def create_caesar_dictionary():
    l=string.ascii_lowercase
    l = list(l)
    d = {}
    for i in range(len(l)):
        d[l[i]]=l[(i+3)%26]
    return d 

f=open('new.txt','r')
g = open('encrypted_new.txt','w')
d=create_caesar_dictionary() 

c = f.read(1)
while (c!=' '):
    g.write(d[c])
    c=f.read(1)
f.close()
g.close()    

