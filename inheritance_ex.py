#Q4)
# class Account:

#     def __init__(self):
#         self.__balance=45000

#     def deposit(self):
#         amt=0
#         amt=int(input("Enter Deposit Amount :"))
#         self.__balance+=amt

#     def withdraw(self):
#         amt=int(input("Enter Amount to Withdraw :"))
#         if(amt<self.__balance):
#             self.__balance-=amt
#             print(amt,"withdrawn Succesfully")
#         else:
#             print("Insufficient Balance")
        
#     def check_balance(self):
#         print("Balance is",self.__balance)

# a1=Account()
# a1.deposit()
# a1.withdraw()
# a1.check_balance()


#Q5)
class Animal:
    def __init__(self):
        pass
    def sound(self):
        print("sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

a=Dog()
a.sound()
    




#Q1)
# class Student:
#     def __init__(self,name,age,course):
#        self.name=name
#        self.age=age
#        self.course=course
#     def display(self):
#         print("Student Name : ",self.name)
#         print("Student Age : ",self.age)
#         print("Student Course : ",self.course)

# s1=Student('Aniket',21,'Computer Science')
# s1.display()

#Q2)
# class Book:
#     def __init__(self):
#         self.title = "I Quit Infosis"
#         self.author = "Pankaj Mittal"
#         self.price = 299

#     def display(self):
#         print(f"Book Title is {self.title} Author is {self.author} price is {self.price}")

# b1 = Book()
# b1.display()

# Q3)
# class Car:
#     wheels=4
#     def __init__(self):
#         self.brand="Mahindra"
#         self.model="suv 700"

#     def display(self):
#         print(self.brand)
#         print(self.model)
#         print(Car.wheels)

#     def change(self):
#         self.brand="Nano"
#         self.model="b6"
#         Car.wheels=2

# c1=Car()
# c1.display()
# c1.change()
# c1.display()
        
