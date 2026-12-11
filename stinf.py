name=input("Enter your name: ")
roll=(input("Enter your roll number: "))
total=0
passed=True
for i in range(1,6):
    subject=input("Enter your subject name:")
    marks=int(input("Enter the marks:"))
    total=total+marks
    if marks<40:
        passed=False
average=total/5
if average>=90:
    grade='A'
elif average>=80:
    grade='B'
elif average>=70:
    grade='C'
elif average>=60:
    grade='D'
else:
    grade='Fail'
print("Student Name: ", name) 
print("Roll Number: ", roll)
print("Student MArks: ", marks)
print("Total Marks: ",total)
print("Average Marks: ", average)
print("Grade: ", grade)
print("Passed: ",passed)
