# Task 1
a = ['20, 23, 58, 89, 100']
b = ['20, 23, 58, 89, 100']
c = a

if a is b:
    print("True, a and b are the same")
else:
    print("False, although they have the same numbers in the list they are stored in different memory locations")
if a is c:
    print("True, a and c are equal to each other")
else:
    print("False, a is not the same as c")

# Task 2
subjects = ['English', 'Maths', 'Science']
restricted_subjects = ['History', 'Art', 'Geography']

user = input("Enter your chosen subject:")

if user in subjects:
    print("You can have this option")
else:
    print("Your subject cannot be chosen")
if user in restricted_subjects:
    print("You cannot have this option")
else:
    print("You can have this option")


# Task 3
view = 1
edit = 2
delete = 4

# Student has View and Edit
student = view | edit
print(student)

if student & edit:
    print("has edit")
else:
    print("no edit")

student = student | delete
print(student)

student = student & ~view
print(student)


# Task 4
number = 8
print(number)

multiplied = number << 2
print(multiplied)

divided = number >> 1
print(divided)
