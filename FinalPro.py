
class Customer:
    def __init__(self, CustomerID, lname, PhoneNumber):
        self.CustomerID = CustomerID
        self.lname = lname
        self.PhoneNumber = PhoneNumber

    def display(self):
        print("The customer's last name is: " & self.lname)
        print("The customer's ID is: " & self.CustomerID)
        print("The customer's Phone Number is: " & self.PhoneNumber)

newCustomID = 1

class Rental:
    def __init__(self, RentID, CustomerID, SkisRent, SnowboardsRent, RentLength):
        self.RentID = RentID
        self.CustomerID = CustomerID
        self.SkisRent = SkisRent
        self.SnowboardsRent = SnowboardsRent
        self.RentLength = RentLength
    
    def display(self):
        print("The rental ID is: " & self.RentID)
        print("The customer ID is: " & self.CustomerID)
        print("The # of Skis Rented is: " & self.SkisRent)
        print("The # of Snowboards Rented is: " & self.SnowboardsRent)
        print("The # of Hours Rented for is: " & self.RentLength)

newRentID = 1

class Shop:
    def __init__(self, InventorySkis, InventorySnowboards, CustomerList, TotalIncome):
        self.InventorySkis = InventorySkis
        self.InventorySnowboards = InventorySnowboards
        self.CustomerList = CustomerList
        self.TotalIncome = TotalIncome
        RentalList = []

    def setupinventory(self, setSkis, setSnowboards):
        self.InventorySkis = setSkis
        self.InventorySnowboards = setSnowboards

    def addcustomer(self):
        NewCustomer = Customer(newCustomID, input("Please Input your last name: "), newCustomID,input("Please input your phone number: "))
        newCustomID += 1
        #makes a new customer object

    def addrental(self):
        SelectedSkis = input("Type # of Skis")
        SelectedBoards = input("Type # of Boards")
        SelectedCustomer = input("Input Customer ID")
        if SelectedSkis + SelectedBoards <=0:
            print("Please get more Skis/Boards")
        else:
            NewRental = Rental(newRentID, SelectedCustomer, SelectedSkis, SelectedBoards)
            print(newRentID)
            newRentID += 1
        #makes a new rental object

    def findcustomer(self, CustomerIDtoFind):
        for Customer in self.CustomerList:
            if Customer.CustomerID == CustomerIDtoFind:
                return Customer
        return None

    def findrental(self, RentalIDtoFind):
        for Rental in self.RentalList:
            if Rental.RentID == RentalIDtoFind:
                return Rental
        return None

    def completerental(self):
        Skis = Rental.SkisRent
        Snowboards = Rental.SnowboardsRent
        Time = Rental.RentLength
        FullPrice = ((Skis * 15) + (Snowboards * 10)) * Time
        self.TotalIncome += FullPrice
        return FullPrice
        #completes current rental

    def findcustomerrental(self, FindCustomerID):
        for Rental in self.RentalList:
            if Rental.CustomerID == FindCustomerID:
                print(Rental)
        return
