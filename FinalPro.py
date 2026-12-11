
class Customer:
    def __init__(self, CustomerID, lname, PhoneNumber):
        self.CustomerID = CustomerID
        self.lname = lname
        self.PhoneNumber = PhoneNumber

    def display(self):
        print("The customer's last name is: " & self.lname)
        print("The customer's ID is: " & self.CustomerID)
        print("The customer's Phone Number is: " & self.PhoneNumber)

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


class Shop:
    def __init__(self, InventorySkis, InventorySnowboards, TotalIncome, newCustomID, newRentID):
        self.InventorySkis = InventorySkis
        self.InventorySnowboards = InventorySnowboards
        self.TotalIncome = TotalIncome
        self.newCustomID = newCustomID
        self.newRentID = newRentID
        CustomerList = []
        RentalList = []

    def setupinventory(self, setSkis, setSnowboards):
        self.InventorySkis = setSkis
        self.InventorySnowboards = setSnowboards

    def addcustomer(self):
        customID = self.newCustomID
        NewCustomer = Customer(customID, input("Please Input your last name: "), input("Please input your phone number: "))
        print(customID)
        self.newCustomID += 1
        #makes a new customer object

    def addrental(self):
        SelectedSkis = input("Type # of Skis: ")
        SelectedBoards = input("Type # of Boards: ")
        SelectedCustomer = input("Input Customer ID: ")
        RentalLength = input("Input Rent Length: ")
        if int(SelectedSkis) + int(SelectedBoards) <=0:
            print("Please get more Skis/Boards")
        else:
            NewRental = Rental(self.newRentID, SelectedCustomer, SelectedSkis, SelectedBoards, RentalLength)
            print(self.newRentID)
            self.newRentID += 1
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
        Skis = self.SkisRent
        Snowboards = self.SnowboardsRent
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
