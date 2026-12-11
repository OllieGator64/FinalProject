import FinalPro

def setupInventory(shop):
	shop.setupinventory()

def addCustomers(shop):
	shop.addcustomer()

def addRental(shop):
	shop.addrental()

def findCustomer(shop):
	shop.findcustomer(input("CustomerID to find:"))

def findRental(shop):
	shop.findrental(input("RentalID to find:"))

def findCustomerRental(shop):
	shop.findcustomerrental(input("Customer for the RentalID:"))

def completeRental(shop):
	shop.completerental()


def FullFunc():
    shop1 = FinalPro.Shop(30, 10, 0, 1, 1)

    print("")
    print("Type 1 to add a Customer")
    print("Type 2 to add a Rental")
    print("Type 3 to find a Customer")
    print("Type 4 to find a Rental")
    print("Type 5 to find a Customer Rental")
    print("Type 6 to finish the Rental")
    print("Type 7 to Quit")
    print("")

    selection = input("Type here: ")

    while selection != "7":
        if selection == "1":
            addCustomers(shop1)
        elif selection == "2":
            addRental(shop1)
        elif selection == "3":
            findCustomer(shop1)
        elif selection == "4":
            findRental(shop1)
        elif selection == "5":
            findCustomerRental(shop1)
        elif selection == "6":
            completeRental(shop1)
        selection = input("Type here: ")

    

FullFunc()