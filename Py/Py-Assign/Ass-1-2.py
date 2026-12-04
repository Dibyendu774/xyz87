# Student Information Program

student_no = int(input("Enter Student Number: "))
student_name = input("Enter Student Name: ")

m1 = float(input("Enter marks of Subject 1: "))
m2 = float(input("Enter marks of Subject 2: "))
m3 = float(input("Enter marks of Subject 3: "))
m4 = float(input("Enter marks of Subject 4: "))

total = m1 + m2 + m3 + m4
average = total / 4

print("\n----- Student Information -----")
print("Student Number:", student_no)
print("Student Name:", student_name)
print("Subject 1 Marks:", m1)
print("Subject 2 Marks:", m2)
print("Subject 3 Marks:", m3)
print("Subject 4 Marks:", m4)
print("Total Marks:", total)
print("Average Marks:", average)