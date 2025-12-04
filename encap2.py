#Encapsulation - 2
class sad:

    def __init__(self):
        self.__maxprice = 100
    def sell(self):
        print("Selling price: {}".format(self.__maxprice))

    def changeMaxprice(self, price):
        self.__maxprice = price

happy = sad()

happy.sell()

happy.__maxprice = 1000
happy.sell()

happy.changeMaxprice (1000)
happy.sell()