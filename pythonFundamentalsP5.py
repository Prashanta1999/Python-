# File operations 
# Open read & close

# f = open("sample.txt","r") # r = read mode , w = write mode 
# data = f.read()
# print(data)
# data = f.readline()
# print(data)



# f = open("sample.txt","w")
# f.write("Text to overwrite \n  the complete data")

# f = open("sample2.txt","x") # to create new file
# f.write("some random text")

# f.close()

#Create a program that:
# Q1. Opens a file in write mode "names.txt" 2.Writes 5 names (one per line) entered by the user 3.Then opens the same file in read mode and prints all names

# with open("names.txt", "w") as f:
#     print("Enter 5 names")
#     for i in range(5):
#         name = input(f"Enter names: {i+1}")
#         f.write(name + "\n")

# print("\nNames in file:")

# with open("names.txt", "r") as f:
#     content=f.read()
#     print(content)


#Create a program that:Q2
# 1.Opens a file in append mode"log.txt"
# 2.Adds a new log entry (like "Program run successfully")
# 3.Opens the file in read mode and prints all logs

# with open("log.txt","a") as f:
#     f.write("Program run successfully\n")

# print("All logs in file:")
# with open("log.txt","r") as f:
#     content=f.read()
#     print(content)



#Create a program that:Q3
# 1.Has a list of numbers:[5, 10, 15, 20, 25]
# 2.Uses a list comprehension to create a new list with only numbers greater than 15
# 3.Prints the new list

# numbers=[5, 10, 15, 20, 25]

# nums = [num for num in numbers if num>15]
# print(nums)



# Q4.Create a Python dictionary of 3 cities and their populations. Save it to "cities.json".
# 1.Then load the JSON and print each city and its population
# 2.Ask the user for a new city & its population - update this info in the json file 

# import json

# cities= {
#     "Delhi": 19000000,
#     "Mumbai": 21000000,
#     "Kolkata": 15000000
# }

# with open("cities.json","w") as f:
#     json.dump(cities, f, indent=4)
# print("Existing cities and populations:")

# with open("cities.json","r") as f:
#     data=json.load(f)

# for cities,population in data.items():
#     print(f"{cities}: {population}")

# new_city = input("\nEnter a new city: ")
# new_population = int(input("Enter its population: "))

# data.update({new_city: new_population})


# with open("cities.json","w") as f:
#     json.dump(data,f,indent=4)

# print("\nUpdated JSON saved successfully!")


# Q5.Write a program that tries to open "data.txt" in read mode. If the file does not exist, catch the exception and print "File not found!".

# try:
#     with open("data.txt", "r") as f:
#         print(f)

# except FileNotFoundError:
#     print("File not found!")