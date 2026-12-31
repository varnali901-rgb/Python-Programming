import numpy as np 
arr = np.array([ 
[100, 200, 300], 
[400, 500, 600], 
[700, 800, 900] 
]) 
print("Original Array:\n", arr) 
print() 
print("Element (1st row, 2nd column):", arr[0, 1]) 
print() 
arr[1, 2] = 100 # updating value 
print("Updated Array:\n", arr) 
print() 
print("First two rows:\n", arr[:2, :]) 
print() 
print("Reversed Array:\n", arr[::-1, ::-1]) 
