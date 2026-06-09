# word = "python"
# print(len(word))

# word1 = "i love"
# word2 = "python"
# print(word1 +" "+word2)

# word = "python"
# print(word[2]) #string is immutable 

#----sub string----
# str = "python"
# print(str[2:4])



# #-----normal formatting------

# a = 5 
# b = 10
# sum= a+b
# print("sum {}".format(sum))
# print("Language is {}".format("python"))
# print("sum of {} & {} is {}".format(a, b, sum))

# #index base formatting
# print("sum of {1} & {0} is {2}".format(a, b, sum)) 

# #value base fromatting
# print("values of var {a} & {b}".format(a=5,b=10))

#-----f-string------
# a=5
# b=10
# print(f"sum of {a} & {b} is {a+b}")

#-----List-------
#List is mutable

# marks=[100,90,80,70,60]
# print(marks[2])

# marks=[100,90,80,70,60]
# marks[2]=85 #assing values in list by usin index no
# print(marks)     

# marks=[100,90,80,70,60] 
# print(marks[1:3])

#-----List-Methode-------
# number =[1,2,3,4,5,6]
# number.append(7) #add one element at the end
# print(number)

# number =[1,2,3,4,5,6]
# number.insert(2,20) #insert element at any index (ex:2 is index no & 20 is the value we want  to insert)
# print(number)

# number =[1,2,20,3,4,5,6]
# number.sort() #arranges  in incresing order
# number.sort(reverse=True) #arranges  in decresing order
# print(number)

# number =[1,2,20,3,4,5,6]
# number.reverse() #reverse order
# print(number)

#-----Using-loops-with-List-------

# nums=[1,2,3,4,5]
# for var in nums:
#     print(var)

# nums=[1,2,3,4,5]
# x=4
# indx=0
# for var in nums:
#     if(var==x):
#         print(indx)
#         break
#     indx+=1


#------Tuples------
# Tuples immutable 

# tup=(1,2,3,4,5)
# print(tup)
# print(tup[2])
# print(len(tup))
# print(type(tup))

# #-----tupel-Methode-------
# tup=(1,2,3,2,2,4,5)
# print(tup.index(2)) #return 1st occurence of the index

# tup=(1,2,3,2,2,4,5)
# print(tup.count(2)) #count the total no of occurances

#-----Dictinory-------
#mutable & unorderd
# info = {
#     "name": "Prashanta",
#     "Cgpa": 7.4,
#     "Subject": ["Science", "Math"]
# }
# print(info)
# print(type(info)) 
# print(info["name"]) #prints the single value associate with the key
# info["Cgpa"]=9.9 #updates the current value with new 
# print(info)

#-----Dictinory-Methodes-------
# info = {
#     "name": "Prashanta",
#     "Cgpa": 7.4,
#     "Subject": ["Science", "Math"]
# }
# print(info["name"])
# print(info.keys()) # returns all the keys

# dist_keys=info.keys()
# print(dist_keys)

# dist_keys=list(info.keys())
# print(type(dist_keys))

# dist_values=list(info.values())  #returns all the values 
# print(dist_values)

# dist_pairs=list(info.items()) # returens all the pairs
# print(dist_pairs)

# print(info.get("name")) #returns the single value associate with the key

# info.update({
#     "city":"jalpiguri"
# })
# print(info)


# #------Sets--------- #set is mutible but collection of unique element is immutable & set is also unorderd
# s={1,2,2,2,3}
# print(s)       # in set you can not have the same value twice 
# print(len(s))
# print(type(s))

# s.add(5) # add new values in sets 
# print(s)

# empty_set = set() # for creation of empty set 
# print(type(empty_set))

#------Sets-Methodes---------
# s={1,2,2,2,3,4}
# print(s)
# s.add(5)
# s.remove(1)
# # s.clear()   # for empty the set
# s.pop() # removes a random value
# print(s)
# If you want to ignore spaces and count only letters:
# unique_chars = set(text.replace(" ", ""))
# s1={1,2,3,4,5}
# s2={4,5,8,9,10}
# print(s1.intersection(s2)) # returns the common value
# print(s1.union(s2)) # returns  all the unique value

#print only unque courses 
# info = [
#     ("Alice", "Math"),
#     ("Bob","Science"),
#     ("Alice","Science"),
#     ("Charlie","Math"),
#     ("Bob","Math"),
#     ("Alice","English"),
#     ("Charlie","English")
# ]
# unique_course = set()
# for tup in info:
#     unique_course.add(tup[1])
# print(unique_course)

#list students inrolls in english
# info = [
#     ("Alice", "Math"),
#     ("Bob","Science"),
#     ("Alice","Science"),
#     ("Charlie","Math"),
#     ("Bob","Math"),
#     ("Alice","English"),
#     ("Charlie","English")
# ]
# for name,course in info:
#     if(course=="English"):
#         print(name)

# #create a  dictinoary(students,set of courses)
# info = [
#     ("Alice", "Math"),
#     ("Bob","Science"),
#     ("Alice","Science"),
#     ("Charlie","Math"),
#     ("Bob","Math"),
#     ("Alice","English"),
#     ("Charlie","English")
# ]

# dist={}
# for name,course in info:
#     if(dist.get(name)==None):
#         dist.update({
#             name:set()
#         })
#         dist[name].add(course)
#     else:
#         dist[name].add(course)
# print(dist)

# Q1. Ask the user for a string and check whether it is a palindrome or not.
# A is a string which is same when we read it forward & backward. Eg -
# “madam”, “racecar” etc.
# palindrome
# [ - A palindrome string is equal to the reversed version of the string. We can
# use a loop to reverse the string manually. ]
#---ANS----#
# n = input(str("enter a string: "))
# rev=""
# for i in n:
#     rev = i+rev  #puts every new character at the front, reversing the order
# if(n==rev):
#     print("it is a palindrome")
# else:
#     print("not an palindrome")


#Given a list of integers compute the average of all numbers in the list.
# num=[1,2,3,4]
# total = 0

# for i in num:
#     total=total+i

# avg = total/len(num)
# print(avg)

# Q3. Input two lists of integers from the user. Merge them into one list and sort the
# result.
# list1=list(map(int,input("Enter list 1 elements separated by space: ").split()))
# list2=list(map(int,input("Enter list 1 elements separated by space: ").split()))
# marge=list1+list2
# marge.sort()
# print(marge)

# Q4. Given a tuple of integers, create:
# • A tuple of all even numbers
# • A tuple of all odd numbers
# tup = tuple(map(int,input("Enter numbers separated by space: ").split()))
# even= []
# odd = []
# for i in tup:
#     if(i%2==0):
#         even.append(i)
#     else:
#         odd.append(i)
# even=tuple(even)
# odd=tuple(odd)
# print("Even numbers tuple:", even)
# print("Odd numbers tuple:", odd)



# Q5. Create a dictionary where:
# • Keys = student names
# • Values = marks (integer)
# Write a menu-based program where user presses a key (’A’, ‘B’, ‘C’, ‘D’)
# depending on the operation they want to perform on the dictionary:
# 1. A - Add a student
# 2. B - Update marks
# 3. C - Search for a student
# 4. D - Display all students and marks

# info = {
#     "ssss":100,
#     "pppp":90,
#     "rrrr":80
# }
# n = input("Chose from A,B,C,D: ")

# if(n=="A"):
#     name=input("enter name to add: ")
#     num=int(input("give num to add: "))
#     info[name]=num
#     print(name, num)
# elif(n=="B"):
#     name=input("enter name to update the number : ")
#     if name  in info:
#         num=int(input("give num to update: "))
#         info[name]=num
#         print("number have been updaetd: ",info)
#     else:
#         print("Student not found!")
# elif(n=="C"):
#     name=input("enter name to search: ")
#     if name in info:      
#         print("student exist") 
#         print("student name:",name)
#         print("student num:",name)
#     else:
#         print("student not exist")
        
# elif(n=="D"):
#     print(info.items())
# else:
#     print("Invalid choice!")


# c Given a list of words:
# words = ["apple", "banana", "kiwi", "cherry", "mango"]
# Create a dictionary that maps each word to its length.
# Example:
# {"apple": 5, "banana": 6, "kiwi": 4, ...}

# words = ["apple", "banana", "kiwi", "cherry", "mango"]

# word_length={}
# for word in words:
#     word_length[word]=len(word)
# print(word_length)

# Q7.Write a program that takes a string from the user and prints the number of
# spaces in the string.
# n = input("inter a string: ")
# spces=0

# for i in n:
#     if(i==" "):
#         spces+=1
# print("total no of spacees: ",spces)

# Q8. Write a program to check whether two lists share no common elements.
# # share no common elements list1 = [1, 2, 3, 4] list2 = [5, 6, 7, 8]
# # share common elements list1 = [1, 2, 3] list2 = [3, 4]
# list1 = [1, 2, 3, 4] 
# list2 = [5, 6, 7, 8]
# set1=set(list1)
# set2=set(list2)

# if len(set1.union(set2)) == len(set1)+len(set2):
#     print("share no common elements")
# else:
#     print("share common elements")
#-----2nd ans of qustion 8-------
# list1 = [1, 2, 3, 4] 
# list2 = [5, 6, 7, 8]
# set1=set(list1)
# set2=set(list2)

# if set1.isdisjoint(set2):
#     print("share no common elements")
# else:
#     print("share common elements")


# Q9. Given a list, print all elements that appear more than once in the list.
# [Hint - use sets]

# list=[1,2,3,2,4,5,3,6,1]

# duplicate=set()
# seen=set()

# for i in list:
#     if i in seen:
#         duplicate.add(i)
#     else:
#         seen.add(i)
# print(duplicate)


# Q10. Ask the user for a string and print:
# • All unique characters
# • The count of unique characters

# string=input("enter  a string")
# unique_characters=set(string)

# print("Unique characters:", unique_characters)

# print("Count of unique characters:", len(unique_characters))
