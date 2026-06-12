# File Handling Challenge

name = input("Enter Name: ")
roll_no = input("Enter Roll Number: ")
branch = input("Enter Branch: ")
marks = input("Enter Marks: ")

file = open("student_data.txt", "w")

file.write("Name: " + name + "\n")
file.write("Roll No: " + roll_no + "\n")
file.write("Branch: " + branch + "\n")
file.write("Marks: " + marks + "\n")

file.close()

print("Student Record Saved Successfully")

print("\nReading File...\n")

file = open("student_data.txt", "r")
print(file.read())
file.close()