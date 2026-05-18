
def Max():
    Amount = int(input("How much do you have : "))
    if Amount >= 500 and Amount <=750:
        print("You can get any two Kurti for this price")
        
    else :
        print("Sorry, you do not have sufficient amount")


def Hotel():
    Amount = int(input("How much do you have : "))
    if Amount >= 100 and Amount <=150:
        print("You can have lunch for the amount")
        
    elif (Amount <= 90) or (Amount >85):
        print("You can have Juice")

    else :
        print("You can have tea")
    


def SuperMarket():
    itemlist =[]
    for i in range(1,4):
        Veg = str(input("Enter the item name : "))
        itemlist.append(Veg)
    print("Your items are :", ",".join(itemlist), " - Thank you for Shopping!")


print('WELCOME TO THE MALL!!')

print("We provide the below Services\nDress \nFood \nSuper Market \nTheatre")

Service = str(input("Enter the service you want :"))

if Service == "Dress":
    Max()

if Service =="Food":
    Hotel()

if Service =="Super Market":
    SuperMarket()

else:
    print("Thank you for coming!")
