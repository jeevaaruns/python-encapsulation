'''class school :
    __school='SCTS'

    def __init__(self,name ,years):
        self.name=name
        self.years=years

    def __display(self):
        print('this is a private info')

obj=school('dhanya',12)
obj.__display()'''

        
'''class bankaccount:
    def __init__(self,accholder,balance):
        self.accholder=accholder
        self.__balance=balance
    def get_balance(self):
        return self.__balance
    def deposit(self,amount):
        if amount>0:
            self.__balance=self.__balance + amount
            print('deposited : ',amount)

        else:
            print('invalid amount')

    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance=self.__balance - amount
            print('withdrawn amount : ',amount)

        else:
            print('insufficient balance')
account=bankaccount('dhanya',3000)
print(account.deposit(2500))
print(account.withdraw(200))'''

'''class computer:
    def __init__(self):
        self.__max_price=900

    def sell(self):
        print('selling price is',self.__max_price)

    def setvalue(self,price):
        self.__max_price=price

c=computer()
c.sell()
c.__max_price=3000
c.sell()
c.setvalue(1000)
c.sell()'''

class point:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    def __str__(self):
        print(self.x,self.y)

p1=point(2,3)
print(p1)
        
        
        

        

        