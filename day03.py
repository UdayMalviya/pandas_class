# import numpy as np


# # # a = np.eye(4, 5, -1) 
# # a  = np.arange(12).reshape(3, 4, order="F")
# # print(a)
# # '''
# #  C = row major
# #  F = column major
# #  '''
# # it = np.nditer(a) 
# # for x in it:
# #     print(x)


# a = np.arange(12).reshape(3, 4, order="C")
# b = np.arange(12).reshape(3, 4, order="F")
# print(a)

# print(b)

# result = np.add(a,b,) # nin 2 nout 1
# print(result)

# print(a.ravel()) # 1D array view
# print(a.flatten()) # 1D array copy
# print(a)

# def addition(x: np.ndarray, y: np.ndarray) -> np.ndarray:
#     return x + y



# func = np.frompyfunc(addition, 2, 1)
# print(func(a, b)) # 2 nout 1

import numpy as np

a = np.arange(1,51)
print(a[(a<20) & (a == 1)]) 



# print(a%2==0)

# b = np.array([1,2,3])

# print(b[[True, False]])


