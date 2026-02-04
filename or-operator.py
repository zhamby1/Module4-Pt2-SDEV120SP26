ticket_price = 10.00
DISCOUNT = 0.10
age = int(input("Please give me your age "))

#or statement in python uses the word or
#some other languages use ||

if age <= 12 or age >= 65:
    ticket_price = ticket_price - (ticket_price * DISCOUNT)
else:
    print("You do not get a discount")

print("Your ticket price is", ticket_price)