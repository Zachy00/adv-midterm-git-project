print("=== STUDENT ENROLLMENT SYSTEM ===")

#Student Info Sheet

full_name = input("Enter Full Name: ")
address = input("Enter Address: ")
age = int(input("Enter Age: "))

#Course Selection Choices
print("\nAvailable Courses:")
print("1. BSIT")
print("2. BSCS")
print("3. BSEMC")

course_choice = input("Select course (1-3): ")

if course_choice == "1":
 course = "BSIT"

elif course_choice == "2":
 course = "BSCS"

elif course_choice == "3":
 course = "BSEMC"

else: course = "Invalid Course Selection, Please select from the following."


#Subject Selection (First)

num_subjects = int(input("\nEnter number of subjects: "))
rate_per_subject = 1500
total_payment = num_subjects * rate_per_subject

#Display Summary

print("\=== ENROLLMENT SUMMARY ===")
print(f"Student NAme: {full_name}")
print(f"Address: {address}")
print(f"Age: {age}")
print(f"Course: {course}")
print(f"Number of Subjects: {num_subjects}")
print(f"Rate per Subject: PHP {rate_per_subject}")
print(f"Total Payment: PHP {total_payment}")

print("Feature Update: Enrollment system improved.")




