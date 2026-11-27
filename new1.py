print("===========================================")
print("STUDENT RESULT MANAGEMENT SYSTEM")
print("===========================================")
print("1. Enter Student Details")
print("2. Calculate Result")
print("3. Display Result")
print("4. Exit")

name = input("Enter your name: ")
roll_number = int(input("Enter your roll number: "))
marks = []
for i in range(5):
    if(i == 0):
        mark = int(input("Enter your marks in Python: "))
        marks.append(mark)
    if(i == 1):
        mark = int(input("Enter your marks in Mathematics: "))
        marks.append(mark)
    if(i == 2):
        mark = int(input("Enter your marks in English: "))
        marks.append(mark)
    if(i == 3):
        mark = int(input("Enter your marks in Database: "))
        marks.append(mark)
    if(i == 4):
        mark = int(input("Enter your marks in Computer: "))
        marks.append(mark)
def calculate_total(marks):
    total = sum(marks)
    return total
def calculate_percentage(total):
    per = total / 5
    return per
def calculate_grade(percentage):
    if(percentage < 50):
        return "F"
    elif(percentage < 60):
        return "D"
    elif(percentage < 70):
        return "C"
    elif(percentage < 80):
        return "B"
    else:
        return "A"
def calculate_result(marks):
    if(all(mark > 40 for mark in marks)):
        return "Pass"
    else:
        return "Fail"
total = calculate_total(marks)
if(total > 500 ):
    print("Invalid Marks")
else:
    percentage = calculate_percentage(total)
    grade = calculate_grade(percentage)
    result = calculate_result(marks)

    print("===========================================")
    print("STUDENT RESULT MANAGEMENT SYSTEM")
    print("===========================================")
    print("Student Name: ", name)
    print("Roll Number: ", roll_number)
    print("Python: ", marks[0])
    print("Mathematics: ", marks[1])
    print("English: ", marks[2])
    print("Database: ", marks[3])
    print("Computer: ", marks[4])
    print("-------------------------------------------")
    print("Total: ", total, "/ 500")
    print(f"Percentage: {percentage:.2f}%")
    print("Grade:", grade)
    print("Result:", result)
    print("===========================================")