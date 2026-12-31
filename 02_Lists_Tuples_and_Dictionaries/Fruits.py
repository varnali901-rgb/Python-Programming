# Initialize a list of 10 fruits
fruits = ["apple", "banana", "mango", "strawberry", "orange",
          "pineapple", "grapes", "kiwi", "watermelon", "apple"]

# a. Display list in reverse order
print("List in reverse order:", fruits[::-1])

# b. Display every 2nd element
print("Every second element:", fruits[1::2])

# c. Display elements starting with letter 's'
print("Fruits starting with 's':")
for fruit in fruits:
    if fruit.startswith('s'):
        print(fruit)

# d. Display list in ascending and descending order
print("Ascending order:", sorted(fruits))
print("Descending order:", sorted(fruits, reverse=True))

# e. Count the number of times 'apple' appears
print("Number of times apple appears:", fruits.count('apple'))

