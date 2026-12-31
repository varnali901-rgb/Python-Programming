import numpy as np
n = int(input("Enter the number of elements:"))
L=[]
  for i in range(n):
    x = int(input("Enter an element:"))
    L.append(x)
arr = np.array(L)
print("NumPy Array:", arr)
