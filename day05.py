import numpy as np 
from numpy import linalg as la

'''
2x +3y = 7
4x + 3y= 11
'''
a = np.array([[2, 3], [4, 3]])
b = np.array([7, 11])
print(la.solve(a, b)) # solve the linear equations
# np.linalg.solve(a, b)

# np.where "
res = np.where(a>=2, np.where(a<4, "Y", "N"), "No")
# print(res)


# any all 
np.random.seed(0)
a = np.random.randint(1, 10, size= (10,))
b = np.random.randint(1, 10, size= (10,))
print(a, b)

print(np.any(a%2==0))
print(np.all(a%2==0))

# stacking 
old = np.stack((a, b), axis=0)
c = np.vstack([a, b])
print(f"Old:\n{old}\n\nNew:\n{c}")

# print("Old\n %s\nNew\n%s" % (old, c))


# spliting
a = np.random.randint(1, 100, size= (50,)).reshape(10,5)
# print(a.shape, a.ndim, a)
for arr in np.array_split(a, 7): # split 
    print(arr)
# print(np.split(a, 10))


print(np.array([4, 'nan']))