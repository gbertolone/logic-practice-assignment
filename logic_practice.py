#Ask the user for their age
age = int(input("Enter your age:"))
#Check if user is over 21
if age >= 21:
        print("You may proceed with purchase.")
else:
        print("Buyer is not over 21 years of age.")

#Ask users for two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter second number: "))

#Compare numbers using all 6 relational operators
print(f"{num1} == {num2} is {num1 == num2}")
print(f"{num1} != {num2} is {num1 != num2}")
print(f"{num1} > {num2} is {num1 > num2}")
print(f"{num1} < {num2} is {num1 < num2}")
print(f"{num1} >= {num2} is {num1 >= num2}")
print(f"{num1} <= {num2} is {num1 <= num2}")

#Ask user if they have vacation days or manager approval
vacation_days = input("Do you have vacation days available? (yes/no): ").lower()
manager_approval = input("Do you have manager approval for vacation? (yes/no): ").lower()

#Checking if they can take vacation time
if vacation_days == "yes" or manager_approval == "yes":
    print("Vacation time approved!")
else:
    print("Vacation time denied.")

#Ask if user has a ticket
has_ticket = input("Do you have an amusement park ticket? (yes/no): ")

#Confirm whether they can enter the park
if not has_ticket == "yes":
    print("You can not enter the park without purchase of a ticket.")
else:
    print("Welcome to the park!")

#Ask user for status
full_time = input("Are you a full-time student? (yes/no): ")
paid_tuition = input("Have you paid your tuition? (yes/no): ")
dean_permission = input("Do you have special permission from the Dean? (yes/no): ")

#Check if student can enroll
if (full_time == "yes" and paid_tuition == "yes") or dean_permission == "yes":
    print("You may enroll in this course.")
else:
    print("You may not enroll in this course.")
