# age = int(input("enter the age: "))

# if age>=18:
#     print("ypu can vote")
# else:
#     print("you cant vote")


# color = input("enter the color: ")

# if color == "red":
#     print("stop")
# elif color == "green":
#     print("go")
# elif color == "yellow":
#     print("hold")
# else:
#     print("you are color blind")

# age = int(input("enter the age: "))

# if (age<13):
#     print("child")
# elif (age>=13 and age<=18):
#     print("teenager")
# elif(age>18):
#     print("adult")


# username = str(input("enter username: "))
# password = int(input("enter the pass: "))

# admin = "sunny"
# pas = 1234

# if(username == admin and password == pas):
#     print("you are loged in ")
# elif(username != admin):
#     print("worng  username")
# else:
#     print("worng password")


# n = int(input("enter the number "))

# if(n%5  == 0 ):
#     print("it is multiple")
# else:
#     print("not a multiple")

# count = 0 # iterator
# while(count <=4):
#     print("Hello World")
#     count += 1  

# i = 4
# while(i>=0):
#     print(i)
#     i -= 1

# n = int(input("enter no: "))
# i = 0
# while(i <9):
#     print(n*(i+1))
#     i+=1

# i = 1 
# while( i <=10):
#     if(i % 6 == 0):
#         break
#     print(i)
#     i+=1 
# print("we are out side of the loop")

# i = 1 
# while( i <=10):
#     if(i % 3 == 0):
#         i+=1 
#         continue
#     print(i)
#     i+=1    
# print("we are out side of the loop")

# string = "hello"

# for var in string:   #  in = maembership operator 
#     print(var)


# word="artificial"
# count = 0 
# for ch in word:
#     if(ch =='a' or ch =='e' or ch =='i' or ch =='o' or ch =='u'):
#         count +=1 
#         print(count)

# for var in range(1, 10 , 2):
#     print(var)

# def hello():
#     print("hello")

# hello()

# def sum(a,b):
#     s=a+b
#     return s
# add=sum(2,2)
# print(add)

# def sum(a,b,c):
#     s=(a+b+c)/3
#     return s
# avg = sum(5,10,15)
# print(avg)
# n = int(input("enter"))
# fact = 1 
# for i in range(1 , n+1):
#     fact = fact*i
# print(fact)


# def calc_factorial(n):
#     fact = 1 
#     for i in range(1 , n+1):
#       fact *= i
#     return fact
# n = int(input("enter"))
# print(calc_factorial(n))


# salary = int(input("enter the ammount: "))

# if(salary < 30000):
#     print(salary*(5/100))
# elif(salary>=30000 and salary<=70000):
#     print(salary*(15/100))
# elif(salary>70000):
#     print(salary*(25/100))

# def even(a,b):
#     for i in range(a , b+1):
#         if (i % 2 == 0):
#             print(i)
# a = int(input("a: " ))        
# b = int(input("b: " ))   

# even(a,b)

# def digits(n):
#     while(n>0):
#         digits=n%10
#         print(digits)
#         n = n//10
# n = int(input("n: " ))
# digits(n)   

# def cnt_dight(n):
#     count =0
#     while(n>0):
#         n= n//10
#         count+=1
#     return count
# n=int(input("n: "))
# print(cnt_dight(n))



# n=int(input("n: "))
# def sum_digit(n):
#     sum=0
#     while(n>0):
#         sum+=n%10
#         n = n // 10
#     return sum
# print(sum_digit(n))

# n= int(input("n: "))
# def divisible(n):
#     for i in range(1,n+1):
#         if(i%3==0 and i%5==0):
#             print(i)
# divisible(n)


# while True:
#     n = input("enter a number or type 'quit' to stop: ")
#     if n.lower() == "quit":
#         break
#     n = float(n)

#     if(n<0):
#         print("negative number")
#     if(n>0):
#         print("positive number")
#     else:
#         print("zero")     

# a = float(input("enter frist number: "))
# b = float(input("enter second number: "))
# operation=input("Enter operation (+, -, *, /): ")

# def  calculator(a, b, operation):
#     if(operation == "+"):
#         print(a+b)
#     elif(operation == "-"):
#         print(a-b)
#     elif(operation == "*"):
#         print(a*b)
#     elif(operation == "/"):
#         if(b==0):
#             return("cant deivide by 0")
#         return a/b
#     else:
#         return "Invalid operation"
# result = calculator(a, b, operation)
# print(result)


# n = int(input("number: "))
# def is_prime(n):
#     if(n<2):
#         return False
#     for i in range(2,n):
#         if(n%i==0):
#             return False
#     return True           
# print(is_prime(n))

# secret = 42   # you can choose any number

# guess = int(input("Guess the number: "))

# if guess > secret:
#     print("Too high")
# elif guess < secret:
#     print("Too low")
# else:
#     print("Correct!")
