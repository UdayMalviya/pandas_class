import numpy as np
from numpy import linalg as la

a  = np.arange(1, 11). reshape(2,5) 
print(a)
# print(a.sum(axis=0)) # sum along the first axis
# print(a.sum(axis=1)) # sum along the first axis

# la.inv
b = a + 1
b = b.T # transpose 
# np.matrix_transpose()
# print(b)
a @ b
np.matmul(a, b)
a = a[:, 1:-1:2]
# st = np.array(['a', 'ber'])
# print(st.dtype)

inverse = la.inv(a) # inverse of a 
print(a, "\n", inverse)


print("Rank of matrix:\n",la.matrix_rank(a)) # rank of a
# print(dir(la)) # list of all functions in linalg module