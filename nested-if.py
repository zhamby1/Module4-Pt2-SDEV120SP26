ticket_price = 10.00
DISCOUNT = 0.10
age = int(input("Please give me your age "))
rating = "G"

#to perform an nested-if we indent an if statement under another if statement
#both must be true for the final if statement's code to run
if rating == "G":
    if age <= 12:
        ticket_price = ticket_price - (ticket_price * DISCOUNT)
    else:
        print("Discount not applied.  Too old")
else:
    print("No discount. Movie not rated G")

print("Your ticket price is", ticket_price)