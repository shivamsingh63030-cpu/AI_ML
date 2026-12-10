# age =21

# if age >=28:
#     print("You are eligible to vote.")
# else:
#     print("You are not eligible to vote.")



# age=int(input("Enter your age: "))
# if age < 13:
#     print("Child")
# elif (age >=13. and age <18):
#     print("teenager")
# else:
#     print("Adult")


# username = input("Enter your username: ")
# password = input("Enter your password: ")

# if (username == "admin" and password == "admin123"):
#     print("Login successful!")
# elif (username!= "admin"):
#     print("Invalid username.") 
# else:
#     print("Invalid password.")



#multiple of 5
# n= int(input("Enter a number: "))

# if n%5==0:
#     print("multiple of 5")
# else:
#     print("not a multiple of 5")


# print if any no is even or odd

# n=int(input("Enter a Number:"))

# if n%2 ==0:
#     print("Even")
# else:
#     print("Odd")


#nested if else
username=input("Enter your username: ")
password=input("Enter your password: ")

if(username=="admin" and password=="admin123"):
    print("Login Successful1")
else:
    if(username!="admin"):
        print("Invalid username")
    else:
        print("Invalid password")