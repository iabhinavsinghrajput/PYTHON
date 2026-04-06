x='abcdefghijklmnopqrstuvwxyz'
'''i=2
print(x[i%26])'''
s='raushan' #we want sbvtibo
z=''
i=0
'''z=z+(x[((x.index(s[i]))+1)%26])
z=z+(x[((x.index(s[i+1]))+1)%26])
z=z+(x[((x.index(s[i+2]))+1)%26])
z=z+(x[((x.index(s[i+3]))+1)%26])
z=z+(x[((x.index(s[i+4]))+1)%26])
z=z+(x[((x.index(s[i+5]))+1)%26])
z=z+(x[((x.index(s[i+6]))+1)%26])'''

#and output is same when we also written as---
k=1
z=z+(x[((x.index(s[i]))+k)%26])
z=z+(x[((x.index(s[i+1]))+k)%26])
z=z+(x[((x.index(s[i+2]))+k)%26])
z=z+(x[((x.index(s[i+3]))+k)%26])
z=z+(x[((x.index(s[i+4]))+k)%26])
z=z+(x[((x.index(s[i+5]))+k)%26])
z=z+(x[((x.index(s[i+6]))+k)%26])
print(z)
