name = input("Enter your name: ")
age_input = input("Enter your age: ")

# check if input is numeric
if age_input.isdigit():
    age = int(age_input)

    print("Hello", name)

    if age < 0:
        print("Age cannot be negative")

    elif age < 13:
        print("You are a Child")

    elif age <= 17:
        print("You are a Teenager")

    elif age <= 59:
        print("You are an Adult")

    else:
        print("You are a Senior Citizen")

    # voting eligibility
    if age >= 18:
        print("You are eligible to vote")
    else:
        print("You are not eligible to vote")

else:
    print("Invalid age input")