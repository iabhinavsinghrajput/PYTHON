# Initialize C to zero. 
# I need to consider two matrices A and B. 
# I need to find the dot product of two lists. 
# I need to pick ith row and jth column in a matrix.

def initialize_mat(dim):
    c=[]
    for i in range(dim):
        c.append([])
    for i in range(dim):
        for j in range(dim):
            c[i].append(0)
    return c        
def dot_product(u,v):
    dim = len(u)
    ans = 0
    for i in range(dim):
        ans = ans+(u[i]*v[i])
    return ans
def row(M,i):
    dim=len(M)
    l=[]
    for k in range(dim):
        l.append(M[i][k])
    return l
def column(M,j):
    dim=len(M)
    l=[]
    for k in range(dim):
        l.append(M[k][j])
    return l
def mat_mul(A,B):
    dim=len(A)
    C=initialize_mat(dim)
    for i in range(dim):
        for j in range(dim):
            C[i][j]=dot_product(row(A,i),column(B,j))
    return C
A=[[1,2,3],[4,5,6],[7,8,9]]
B=[[1,1,1],[2,2,2],[3,3,3]]
print(mat_mul(A,B))        

