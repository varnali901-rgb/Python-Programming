n = int(input("Enter number of elements: "))

lst = []

for i in range(n):
    num = int(input("Enter an integer: "))
    lst.append(num)

print("Original List:", lst)

print("Maximum Value:", max(lst))

print("Minimum Value:", min(lst))

print("Sum of all values:", sum(lst))

if len(lst) >= 4:
    lst.pop(3)
    print("List after removing the 4th element:", lst)
else:
    print("List has less than 4 elements.")

