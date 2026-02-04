age = int(input("Please give me your age "))
citizen = input("Are you a US citizen?  Press y and enter for yes, or n and enter for no ")

#to use the and operator in Python you just use the word and
#in other languages they may use the double ampersands (&&)

if age >= 18 and citizen == "y":
    print("You can vote!")

else:
    print("You cannot vote")