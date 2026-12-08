import FinalPro

def setupInventory():
	FinalPro.Shop.setupinventory(input("Select Total Pairs of Skis: "), input("Select Total Snowboards: "))

def addCustomers():
	FinalPro.Shop.addcustomer()

def addRental():
	FinalPro.Shop.addrental()

def findCustomer():
	FinalPro.Shop.findcustomer(input("CustomerID to find:"))

def findRental():
	FinalPro.Shop.findrental(input("RentalID to find:"))

def findCustomerRental():
	FinalPro.Shop.findcustomerrental(input("Customer for the RentalID:"))

def completeRental():
	FinalPro.Shop.completerental()


def FullFunc():
    setupInventory()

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



FullFunc()