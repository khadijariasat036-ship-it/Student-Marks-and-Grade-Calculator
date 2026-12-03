# Student Marks and Grade Calculator
print("\n===== STUDENT RESULT REPORT =====")

student_name = input("Enter student name")
print("Student Name:", student_name)
maths = float(input("Enter Maths marks:"))
print("Maths Marks:", maths)

english = float(input("Enter English marks:"))
print("English Marks:", english)

physics = float(input("Enter Physics marks:"))
print("Physics Marks:", physics)

chemistry = float(input("Enter Chemistry marks:"))
print("Chemistry Marks:", chemistry)

computer = float(input("Enter Computer marks:"))
print("Computer Marks:", computer)

total = maths + english + physics + chemistry + computer
print("Total marks:", total)


print("Out of:", 500)
percentage = (total/500) * 100
print("Percentage:", percentage, "%")

if percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "Fail"

print("Final Grade:", grade)

print("=================================")