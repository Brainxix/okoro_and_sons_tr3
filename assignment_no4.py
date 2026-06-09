#Okoro and Sons company is recruiting for the following departments: Engineering, Admin, Customer Care, and Security. 

print("Welcome to Okoro and Sons company!")
print("The following departments are available for recruitment: \n1. Engineering \n2. Admin \n3. Customer Care \n4. Security")


#ask the user to enter their age
age = int(input("Please enter your age: "))

#ask the user to enter their gender
gender = input("Please enter your gender (M/F): ").upper()

#then determine the department the user is eligible to apply, based on their age and gender
if age < 18 or age > 50:
    print("Sorry, you do not meet the age criteria for any department. Thank you for your interest in Okoro and Sons company.")
    
    
    
    if gender == "M" and age >= 18 and age <= 25:
        print("Congratulations! You are eligible to apply for Customer Care department.")

    elif gender == "F" and age >= 18 and age <= 31:
        print("Congratulations! You are eligible to apply for Customer Care department")
        
    elif gender == "M" and age >18 and age < 45:
        print("Congratulations! You are eligible to apply for Engineering department.")

    elif gender == "F" and age >31 and age <= 50:
        print("Congratulations! You are eligible to apply for Admin department.")

    elif gender == "M" and age >= 45 and age <= 50:
        print("Congratulations! You are eligible to apply for Security department.")


else:
    print("Thank you for your interest, pls try again when eligible.")