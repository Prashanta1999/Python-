# class Student:
#     subject="python"
#     college="ABC"
#     year="4th"


# stu1=Student()
# print(stu1.subject,stu1.college,stu1.year)

# ------Constructor &  types of Constructor----------
# class Student:
#     def __init__(self,name,cgpa): # parametrized constructor
#         self.name = name
#         self.cgpa = cgpa
#     def get_cgpa(self):
#         return self.cgpa


# stu1=Student("sunny",9.9)
# stu2=Student("prashanta",9.8)
# stu3=Student("hanzo",9.7) 

# print(stu1.name)
# print(stu2.name)
# print(stu3.name)

# print(stu1.get_cgpa())


# ------------ Attributes class & instance ------------

class Student:
    College_name = "abc"  # calss Attribute 
    PI = 3.1
    def __init__(self,name,cgpa):
        self.name=name # Instance Attribute  and  when there a attribute has same name both in clss & intance then intances attributes get higher priority 
        self.cgpa=cgpa
        self.PI = 3.14
        

std1=Student("sunny",9.9)

print(std1.name) #for access the instance attributes we use obj name
print(Student.College_name) # for access the class  attributes we use class or obj name
print(std1.College_name)
print(std1.PI)


# # ----------- instance,class & Static methodes--------------

# class Laptop:
#     Stroage_type = "ssd"

#     def __init__(self,RAM,stroage):
#         self.RAM=RAM
#         self.stroage=stroage

#     @classmethod
#     def get_storage_type(cls): # Class methode--it only access class attributes
#         print(f"Stroage type = {cls.Stroage_type}") 

#     def get_info(self): # Instance methode-- it can acccess class and instance attributes both 
#         print(f"laptop has {self.RAM} ram and {self.stroage} {self.Stroage_type}")

#     @staticmethod #static methode 
#     def calulate_dicount(price,dis):
#         final_price = price - (dis*price/100)
#         print(f"discounted price= {final_price}")

# l1=Laptop("16gb","512gb") 
# l1.get_info()
# Laptop.get_storage_type()
# l1.calulate_dicount(40_000,10)


# #---------Practice Problem--------
# #Design & create  a online store for Products(name,price).
# #Track total product being created. 
# #Create a Static methode to calculate  discount on each product based on a % parameter. 

# class Store:
#     count = 0 # class attribute 
#     def __init__(self,name,price):  #constructer
#         self.name=name  # instance attribute 
#         self.price=price
#         Store.count +=1
#     def get_info(self): #instance methode 
#         print(f"for the {self.name} the price is rs.{self.price}") 
#     @classmethod
#     def get_count(cls): #class methode
#         print(f"the total no of the product in Store is = {cls.count}")

#     @staticmethod   #static methode 
#     def calculate_discount(price,dis):
#         final_price = price - (price*dis/100)
#         print(f"Discounted price = {final_price}")

# product1 =Store("phone",10_000)
# product2 =Store("laptop",40_000)
# product3 =Store("pen",10)

# print(product1.price)
# product1.get_info()
# Store.get_count()
# product1.calculate_discount(product1.price,10)




# #-----------------------------Encapsulation in OOPs---------------------------------------


# class BankAccount:
#     def __init__(self,name,balance):
#         self.name=name # public
#         self.__balance=balance #_balance means protected __balance means priveted(data mangling)

#     def get_balance(self): #getter for accessing the priveted value
#         return self.__balance
        
#     def set_balance(self,newBalance): #setter is for update the priveted value with new value
#         self.__balance=newBalance

# acc1=BankAccount("sunny",10_0000)

# acc1.set_balance(20_0000) 
# print(acc1.name , acc1.get_balance())




# #-----------------------------Inheritence in OOPs---------------------------------------

# class Employee:
#     Start_time="10am"
#     End_time ="6pm"

#     def change_time(self,new_end_Time):
#         self.End_time=new_end_Time
        


# class Teacher(Employee):
#     def __init__(self,subject):
#         self.subject = subject

# class AdminStaff(Employee):
#     def __init__(self,roel):
#         self.role=roel


# t1=Teacher("Math")
# t1.change_time("9pm") 
# print(t1.subject,t1.Start_time,t1.End_time)

# staff1 = AdminStaff("manager")
# print(staff1.role,staff1.Start_time,staff1.End_time)

# #-------multi level inheritence------

# class Employee:
#     Start_time="10am"
#     End_time ="6pm"


# class AdminStaff(Employee):
#     def __init__(self,roel):
#         self.role=roel

# class Accountent(AdminStaff):
#     def __init__(self,salary,role):
#         super().__init__(role) # using super class we can invoke praent class
#         self.salary = salary

# acc1= Accountent(25_000,"CA")
# print(acc1.salary,acc1.Start_time,acc1.role)


# #--------multiple inhertance---------

# class Teacher:
#     def __init__(self, salary):
#         self.salary=salary

# class Student:
#     def __init__(self,gpa):
#         self.gpa=gpa
# class TA(Teacher,Student):
#     def __init__(self, salary,gpa,name):
#         super().__init__(salary)
#         Student.__init__(self,gpa)
#         self.name=name
# ta1=TA(30_000,9.9,"sunny")
# print(ta1.name,ta1.gpa,ta1.salary)




# #-----------------------------Abstruction in OOPs---------------------------------------

# from abc import ABC ,abstractmethod

# class Animal(ABC):
#     @abstractmethod
#     def make_sound(self):
#         pass

# class Lion(Animal):
#     def make_sound(self):
#         print("Roar!")


# class Cow(Animal):
#     def make_sound(self):
#         print("Moo!")


# lion = Lion()
# lion.make_sound() 

# cow=Cow()
# cow.make_sound()



# #----------------------------=Polymorphism in OOPs---------------------------------------

# #-----Function overriding---> 

# class Empolyee:
#     def get_designation(self):
#         print("designation = Empolyee")

# class Teacher(Employee):
#     def get_designation(self):
#         print("designation = Teacher")

# t1=Teacher()
# t1.get_designation()


# #--------Duck Typing------>

# class Empolyee:
#     def get_designation(self):
#         print("designation = Empolyee")

# class Teacher:
#     def get_designation(self):
#         print("designation = Teacher")

# t1=Teacher()
# t1.get_designation()

# emp1=Empolyee()
# emp1.get_designation()



#===========================Assignment Problems=========================================

#Concept:Classes&Objects
#Q1. Create a BankAccount	class with attributes account_number,owner_name, and balance.
#Add methods to deposit,withdraw,and checkbalance.


# class BankAccount:
#     def __init__(self,account_number,owner_name,balance):
#         self.account_number=account_number
#         self.owner_name=owner_name
#         self.balance=balance
    
#     def deposit(self,ammount):
#         self.balance+=ammount
#         print(f"Rs{ammount} deposit succesfully")

#     def withdraw(self,ammount):
#         if ammount > self.balance:
#             print("Insufficent balance")
#         else:
#             self.balance -= ammount
#             print(f"₹{ammount} withdrawn successfully!")

#     def checkbalance(self):
#         print(f"Current Balance: {self.balance}")
        
# Ba=BankAccount("1234","sunny",10_0000)

# Ba.deposit(50_000)
# Ba.withdraw(10_000)
# Ba.checkbalance()


#Concept:Classes&Objects
# Q2.Createaclass	Book with the following attributes:
# •	title
# •	author
# •	listofreviews
#  
#   And add methods to:
# •	addanewreview
# •	countreviews
# •	displayallreviews


# class Book:
  
#     def __init__(self,title,author):
#         self.title=title
#         self.author=author
#         self.list_of_reviews=[]
       
#     def add_new_reviews(self,reviews):
#         self.list_of_reviews.append(reviews)
#         print("Review added succesfully: ")

    
#     def Count_reviews(self):
#         return len(self.list_of_reviews)

#     def display_all_reviews(self):
#         if len(self.list_of_reviews) == 0:
#             print("No reviews added")
#         else:
#             for i in self.list_of_reviews:
#                 print("-", i)
#             # print(f"- {self.list_of_reviews}")

# b = Book("Python Basics", "John Doe")

# b.add_new_reviews("ggggggg")
# b.add_new_reviews("ahhhhhhh")
# b.add_new_reviews("Easy to understand.")
# b.add_new_reviews("Very helpful book!")

# print("\nTotal no. of reviews:", b.Count_reviews())
# print(f"all the reviews are: ")
# b.display_all_reviews()




#Concept:Encapsulation
#Q3. Create a class	Student with private attributes _name,_roll_no,and_marks.Provide getter and setter methods with validation(e.g.,markscannotbe negative,rollnumber has to be between 1&100 &name can not be empty).


# class Student:
#     def __init__(self,name,roll_no,marks):
#         self.set_name(name)
#         self.set_roll_no(roll_no)
#         self.set_marks(marks)
    
#     # ------------------ GETTERS ------------------
#     def get_marks(self):
#         return self.__marks
#     def get_roll_no(self):
#         return self.__roll_no
#     def get_name(self):
#         return self.__name
    
#     # ------------------ SETTERS ------------------
#     def set_marks(self,marks):
#         if marks < 0:
#             print("mraks acn not be negetive")
#             self.__marks = marks
#             self.__marks= 0

#     def set_roll_no(self,rollno): 
#         if(rollno >0 and rollno <=100):
#             self.__roll_no=rollno
#         else:
#             print("give roll no between 1&100 =  ")
#             self.__roll_no= 0 

#     def set_name(self,name):
#         if(name.strip() == ""): # strip() Removes spaces from both start and end of a string.
#             print("name cant be empty")
#             self.__name = "Unknown"   # <-- add a fallback value
#         else:
#             self.__name= name


# s1 = Student("",0,-93)
# print(s1.get_name())
# print(s1.get_marks())
# print(s1.get_roll_no())


#Concept:FunctionOverriding
#Q4.Create a class Shape with a method area().
#Create subclasses Circle ,Rectangel	,Tringle and that override the area() method.

# import math
# class Shape:
#     def area(self):
#         print("Area method not implemented for generic shape.")

# class Circle(Shape):
#     def __init__(self,radious):
#         self.radious=radious
#     def area(self):
#         return math.pi* self.radious **2

# class Rectangle(Shape):
#     def __init__(self,length,width):
#         self.length=length
#         self.width=width
#     def area(self):
#         return self.length * self.width

# class Triangle(Shape):
#     def __init__(self,base,hight):
#         self.base=base
#         self.high=hight
#     def area(self):
#         return 0.5*self.base * self.high
    
# c = Circle(5)
# r = Rectangle(4, 6)
# t = Triangle(3, 8)

# print("Circle area:", c.area())
# print("Rectangle area:", r.area())
# print("Triangle area:", t.area())


#Concept:Inheritance 
# Q5.Create a base class Vehicle with attributes like brandand model. #Create two sub classes Car and Bike that add extra attributes-seats(inCar) & engine_cc (in Bike).

# class Vehicle:
#     def __init__(self,brand,model):
#         self.brand=brand
#         self.model=model

#     def display_info(self):
#         print(f"brand: {self.brand}")
#         print(f"model: {self.model}")

# class car(Vehicle):
#     def __init__(self, brand, model,seats):
#         super().__init__(brand, model)  # call Vehicle constructor
#         self.seats=seats
    
#     def  display_info(self):
#         super().display_info() # # call base class method
#         print(f"Seats: {self.seats}")
# class Bike(Vehicle):
#     def __init__(self, brand, model,engine_cc):
#         super().__init__(brand, model)
#         self.engine_cc=engine_cc
#     def display_info(self):
#         super().display_info()
#         print(f"Engine Capacity: {self.engine_cc}")

# car1 = car("Toyota", "Corolla", 5)
# bike1 = Bike("Yamaha", "R15", 150)

# print(f"Car Details: {car1.display_info()}")
# print(f"Bike Details: {bike1.display_info()}")


# Q6.Create an abstract class Employee with an abstract method calculate_salary().
# Create subclasses:

# Intern

# FullTimeEmployee

# ContractEmployee

# Each subclass must implement salary calculation differently.




#Concept:Abstraction
#Q6. Create an abstract class Employee with an abstract method calculate_salary().Create subclasses Intern,FullTimeEmployee,ContractEmployee and that implement the method differently.


# from abc import ABC,abstractmethod

# class Employee(ABC):
#     @abstractmethod
#     def calculate_salary(self):
#         pass


# class Intern(Employee):
#     def __init__(self,stipen):
#         self.stipen=stipen
#     def calculate_salary(self):
#         return self.stipen
    

# class  FullTimeEmployee(Employee):
#     def __init__(self,base_salary,bonus):
#         self.base_salary=base_salary
#         self.bonus=bonus
#     def calculate_salary(self):
#         return self.base_salary + self.bonus
    

# class  ContractEmployee(Employee):
#     def __init__(self,hourly_rate,workingHours):
#         self.hourly_rate=hourly_rate
#         self.workingHours=workingHours
#     def calculate_salary(self):
#         return self.workingHours * self.hourly_rate    
    
# intern = Intern(8000)
# full_time = FullTimeEmployee(30000, 5000)
# contract = ContractEmployee(500, 40)

# print("Intern Salary:", intern.calculate_salary())
# print("Full-time Employee Salary:", full_time.calculate_salary())
# print("Contract Employee Salary:", contract.calculate_salary())


#Concept:Constructor Overloading(with Default Parameters)
#Q7.Create a class Person that allows the constructor to work with:
#•	nameonly
#•	name+age
#•	name+age+address
# As direct constructor over loading(multiple constructors)are not allowed but we have to use default parameters to simulate constructor over loading.

# class Person:
#     def __init__(self,name ,age=None,address=None):
#         self.name=name
#         self.age=age
#         self.address=address
    
#     def display(self):
#         print(f"name= {self.name}")
#         print(f"age= {self.age}")
#         print(f"address= {self.address}")

# p1 = Person("sunny")
# p1.display() 

# p2 = Person("prashanta", 26)
# p2.display() 

# p3 = Person("saitama", 35, "jalpaiguri")
# p3.display() 



#Concept:Instance & Class Attributes 
# Q8. Create a class Player with: 
# •	a class variable player_count 
# •	instance variables name and level Track how many players were created.

# class Plyer:
#     player_count = 0

#     def __init__(self,name,level):
#         self.name=name
#         self.level=level
#         Plyer.player_count += 1

#     def info(self):
#         print(f"Plyer name: {self.name}")
#         print(f"Plyer level: {self.level}")
    
#     @classmethod
#     def get_count(cls):
#         print(f"Total players created: {cls.player_count}")

# p1=Plyer("hanzo", 230)
# p2=Plyer("mighty", 231)
# p2=Plyer("asspuss", 30)
# Plyer.get_count()
# p1.info()
# p2.info()
# p2.info()


#Concept:Multiple Inheritance 
# Q9.Create the following classes:Herbivore,Carnivore,Omnivore withsome attributes&methods.Then create a class Bear that inherits from all theabove classes to showcasehow multiple inheritance works


# class Herbivore:
#     def __init__(self):
#         self.type1="Herbivore"
#     def eatPlants(self):
#         print("Eats plants and vegetation.")

# class Carnivore:
#     def __init__(self):
#         self.type2="Carnivore"
#     def eatMeat(self):
#         print("Eat meat")

# class Omnivore:
#     def __init__(self):
#         self.type3="Omnivore"
#     def eatBoth(self):
#         print("Eats plants,vegetation and meat.")

# class Bear(Herbivore,Carnivore,Omnivore):
#     def __init__(self,name):
#         self.name=name

#         # Call each parent class constructor manually
#         Herbivore.__init__(self)
#         Carnivore.__init__(self)
#         Omnivore.__init__(self)

    
#     def info(self):
#         print(f"Bear Name: {self.name}")
#         print("Capabilities:")
#         print("-", self.type1)
#         print("-", self.type2)
#         print("-", self.type3)


        
# b=Bear("Brown Bear")
# b.info()
# b.eatPlants()
# b.eatMeat()
# b.eatBoth()
