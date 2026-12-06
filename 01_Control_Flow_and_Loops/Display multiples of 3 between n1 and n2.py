n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

print("Multiples of 3 are:")

for i in range(n1, n2 + 1):
    if i % 3 == 0:
        print(i)
