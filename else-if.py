#multiple-alternative - more than 2 choices or branches
#usually deals with ranges, oir having multiple conditions to check with different outcomes
#also used in case statement situations (ie the value can only be one of the following values)
#to do this in python, we would use an else-if statement...python calls this an elif
#there are no switch/case statements in python, just else-ifs

#below is a good example of when to use an elif statement
#we are going to change a numerical grade into a letter grade using rangers (like a gradebook)
#ie  A = 90-100, B = 80-89, C = 70-79, D = 60-69, everything else if a F

number_grade = 81
letter_grade = ""

if number_grade >= 90:
    letter_grade = "A"

#you cannot have an elif without an if
#lets say your number grade = 81
#well 81 is technically greater than 70 or 60, so why doesnt the letter grade change to a c or d
#short-circuit evaluation
#as soon as a condition is met, it exits the elif structure and skips the rest of any other elif/else checks
elif number_grade >= 80:
    letter_grade = "B"

elif number_grade >= 70:
    letter_grade = "C"

elif number_grade >= 60:
    letter_grade = "D"

else:
    letter_grade = "F"

print("Your letter grade is", letter_grade)