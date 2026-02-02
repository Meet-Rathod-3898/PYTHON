class train:
    def __init__(self, name, fare, seats):
        self.name = name
        self.fare = fare
        self.seats = seats
    def getStatus(self):
        print(f"The name of the train is {self.name}.")
        print(f"The number of seats available in the train are {self.seats}.")
    def fareInfo(self):
        print(f"The fare of the train is {self.fare} Rs.")
    def bookTicket(self):
        if self.seats > 0:
            print("Your ticket has been booked!")
            self.seats -= 1
        else:
            print("Sorry, no seats available!")
intercity = train("Intercity Express", 500, 49)
intercity.getStatus()