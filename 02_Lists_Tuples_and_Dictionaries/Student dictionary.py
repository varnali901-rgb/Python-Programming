student = {}

student["name"] = input("Enter the student's name: ")
student["class"] = input("Enter the class: ")
student["age"] = int(input("Enter the age: "))
student["percentage"] = float(input("Enter the percentage: "))

print("Original Dictionary:", student)

student["name"] = input("Enter the new name: ")

student["city"] = input("Enter city: ")

print("Updated Dictionary:", student)

print("Student Name:", student["name"])
print("Student City:", student["city"])
