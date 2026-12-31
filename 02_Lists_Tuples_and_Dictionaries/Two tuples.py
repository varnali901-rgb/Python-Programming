t1 = (10, 20, 30, 40)
t2 = (50, 60, 70, 80)

# a. Merge the two tuples
t3 = t1 + t2

print("First Tuple:", t1)
print("Second Tuple:", t2)
print("Merged Tuple:", t3)

# b. Display all elements along with their index
print("Elements along with their index:")

for i in range(len(t3)):
    print("Index:", i, "Element:", t3[i])
