r1 = [1,2,3]
r2 = [4,5,6]
r3 = [7,8,9]

s1 = [1,1,1]
s2 = [2,2,2]
s3 = [3,3,3]

A = []
B = []
A.append(r1)
A.append(r2)
A.append(r3)

B.append(s1)
B.append(s2)
B.append(s3)

C = [[0,0,0],[0,0,0],[0,0,0]]
dim = 3
#C[2][1] is the dot product of 2nd row of A and 1st column of B
for i in range(dim):
    for j in range(dim):
        for k in range(dim):
            C[i][j] = C[i][j]+A[i][k]*B[k][j]
print(C)

'''

import numpy as np
A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
B = [[1, 1,1],[2,2,2],[3,3,3]]
x=numpy.array(A)
y=numpy.array(B)
print(A@B)
'''