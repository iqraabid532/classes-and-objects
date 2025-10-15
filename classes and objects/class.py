 # Simple Calculator in Python

# Take input from the user
num1 = int(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = int(input("Enter second number: "))

# Perform calculation
if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."
else:
    result = "Invalid operator!"

# Display result
print("Result:", result)


class Student:
    # Class attribute
    school_name = "ABC High School"

    def __init__(self, name, roll_no, grade):
        self.name = name
        self.roll_no = roll_no
        self.grade = grade

    def display_info(self):
        print(f"Student Name: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print(f"Grade: {self.grade}")
        print(f"School: {Student.school_name}")

# Usage 
s1 = Student("iqra", 59, "12th")
s1.display_info()



class Student:
    school_name = "RAHIM PUBLIC SCHOOL"

    def __init__(self, name, roll_no, course):
        self.name = name
        self.roll_no = roll_no
        self.course = course  # Fixed: Assign course to self

    def display_info(self):
        print(f"Student Name: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print(f"Course: {self.course}")
        print(f"School: {Student.school_name}")

# Usage
s1 = Student("iqra", 59, "PITP")
s1.display_info()
