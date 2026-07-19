print("Welcome to Raj's Grade 10 Enrolment System!")
age = int(input("Please enter the student's age:  "))

if age >= 10:
    if age <= 20: 
        print("Student is eligible to enrol in Raj's class.")
    else:
        print("Student is too old to enrol in Raj's class.")
else:
    print("Student is not eligible to enrol Raj's class as student is below 10.")