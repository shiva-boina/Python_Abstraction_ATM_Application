from abc import ABC,abstractmethod
class ATM(ABC):
    @abstractmethod
    def deposit(self):
        pass
    @abstractmethod
    def withdrawal(self):
        pass
    @abstractmethod
    def check_balance(self):
        pass
    @abstractmethod
    def pin_validation(self):
        pass
    @abstractmethod
    def pin_change(self):
        pass
class ATM_impl(ATM):
    def __init__(self,balance,O_pin):
        self.balance=balance
        self.O_pin=O_pin
    def pin_validation(self,pin):
        if self.O_pin==pin:
            return True
        return False
    def pin_change(self):
        if s.pin_validation(int(input("Enter pin:"))):
        # pin=int(input("Enter pin:"))
        # if self.O_pin==pin:
            N_pin=int(input("Enter new pin:"))
            if N_pin!=self.O_pin:
                self.O_pin=N_pin
                r_pin=int(input("Enter again new pin:"))
                if self.O_pin==r_pin:
                    return "Pin Successfully Changed"
                else:
                    print("Your privious pin not matched")
                    print(s.pin_change())
            else:
                print("Your entered pin matched with previous pin")
                print(s.pin_change())
        else:
            print("You entered wrong pin")
            print(s.pin_change())
        # else:
        #     print("You entered wrong pin")
        #     print(s.pin_change())
    def deposit(self):
        amount=int(input("Enter deposit amount:"))
        if amount>0 and self.balance<=0:
            self.balance+=amount
            return "Successfully deposited..."
        return "Invalid Amount"
    def withdrawal(self):
        amount=int(input("Enter withdrawal amount:"))
        if amount>0 and amount<=self.balance:
            self.balance-=amount
            return "Successfully withdrawl..."
        return "Invalid Amount"
    def check_balance(self):
        return self.balance
s=ATM_impl(10000,1818)
# while 
c=0
while c<3:
    if s.pin_validation(int(input("Enter pin:"))):
        while True:
            ss='''Welcome To ATM
            1.For deposit
            2.For Withdrawl
            3.For check Balance
            4.For pin change
            0.For exit'''
            print(ss)
            print("__________________________________")
            option=int(input("Enter any one option:"))
            if option==1:
                print(s.deposit())
            elif option==2:
                print(s.withdrawal())
            elif option==3:
                print(s.check_balance())
            elif option==4:
                print(s.pin_change())
            elif option==0:
                print("Thank You Visit again ")
                f=True
                break
            else:print("Enter valid option")
        if f==True:
            break
    else:
        c+=1
        print("You enterd wrong pin Try again")
else:print("You entered too many times wrong pin,Try after 24 hrs")

