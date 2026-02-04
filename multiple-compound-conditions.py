age = int(input("Please give me your age "))
citizen = input("Are you a US citizen?  y and enter for yes, n and enter for no ")
working_visa = input("Do you have a working visa? ")

#when combining multiple conditions, make sure you are evaluating in the right order and that you use parenthesis () when needing something to evaluate first

if age >= 18 and (citizen == "y" or working_visa == "y"):
    print("You can vote")
else:
    print("You cannot vote")