# # for loop 
# a = range(1,20,1)
# for i in a:
#     print(i)


# n = int(input("Which table you want ? "))
# for i in range(n,(n*19)+1,n):

#     print(i)

# strings me indexing 0 hoti hai or jb string me loop lagega to sentence ki length measure krte hai phale length ka formula (len(a
# 
# a
# for i in range(1,21):
#     if i == 15:
#         break 
#     print(i)

# for i in range(1,21):
#     if i == 15:
#         continue
#     print(i)



# accept an integer and print hello world an time
# n = int(input("please tell me your number"))
# for i in range (n):
#     print("hello world")



# print natural number up to n
# 
#     print(i)

# # revers loop 
# n = int(input("please tell your number"))
# for i in range (n,0,-1):
#     print(i)

#  Write a Python program to swap two variables. 
# swapping two number
# a = 71000
# b = 4700000
# print("before swapping:")
# print("a=",a)
# print("b=",b)
# #swapping
# a,b = b,a
# print("after swapping:")
# print("a=",a)
# print("b=",b)


# even number and odd number find
# num = int(input("please tell me your number :-"))
# if num%2 == 0:
#     print("even number")
# else:
#     print("odd number")
# name = input ("please tell me your name :-")
# age = int(input("please tell your age :-"))
# if age >= 18:
#     print (f"Hello {name} you are a valid ")

# else:
#     print (f"Hello {name} you are not a valid ")
 

# leap year
# year = int(input("tell your year :-"))

# if year %100 == 0 and year %400 == 0:
#     print("its a leap year ")
# elif year %100 != 0 and year %4 == 0:
#     print("its a leap year")
# else:
#     print("its a normal year")
# temprature find
# t = int(input("please tell the temprature :-"))
# if t < 0:
#     print("Freezing cold")
# elif t >= 0 and t <10:
#     print("very cold")
# elif t >= 10 and  t <20:
#     print("cold")
# elif t >= 20 and t <30:
#     print("plesant")
# elif t >= 30 and t <40:
#     print("hot")
# else:
#     print("temprature is very hot")


# loop
# for loop 
# a = range (1000 )
# for i in a:
#     print(i)

# function program 
# def hello():
#     print("this is a hello function so I am doing hello")
# hello()
   
# function parameter and arrguments
# TYPES OF ARRGUMENTS
# poisitional arrguments
# def sum(a,b):
#     print(f"The sum of your number is {a + b}")
# sum(12,67)
# sum(14,87)

#  keyword arrgument 
# def hello(name,age):
#     print(f"your name is {name} and your age is {age}")
# # hello(age = 19, name = "janvi") this is called kerword arrgument

# DEFAOULT PARAMETER AND ARRGUMENT
# def sum(a,b=34):
#     print(f"the sum is{a+b}")
# # sum(23,67)/yah pr default arrgument ki jagah replace ki hai


# pallindrome
# def pallindrome(st):
#     rev = ""
#     for i in range(len((st)-1,-1,-1)):
#     rev = rev + st[i]
# if rev == st:
#     print("pallindromee")
# else:
#     print("not a pallindrome")

# pallindrome("naman")
# pallindrome("janvi")
# galat hai  


# 
# def hello():
#     return("how are you")
# print(hello())

#    DATA STRUCTURES
# list traversing 
# 1ST WAY USING INDEX
# list pr loop chalna  
# a = [12,13,14,15,16,34.6]
# for i in range(len(a)):
#     print(a[i])
# #     # list pr loop chalna 
# # 2nd way directly on values
# for i in a:
#     print(i)
# #  isme index ko nhi access kr sakte hai so 1st method are mostly use


# for loop quetions
# Que1 accept an integer and print hello world n times
# n = int(input("please tell your number"))
# for i in range(n):
#     print("hellow world")

# Que2 print natural number up to n.
# n= int(input("please tell me your number"))
# for i in range(1,n+1):
#     print(i)

# que3 reverse for loop print n to 1.
# n= int(input("please tell your number"))
# for i in range(n,0,-1):
#     print(i)

# que4 take a number as input and print its table
# n = int(input("which table you want :-"))
# for i in range(1,11):
#     print(f"{n} * {i} = {n*i}")

# que5  sum up to n terms.
# n= int(input("please tell your number"))
# sum = 0 
# for i in range(1,n+1):
#     sum = sum + i
# print(f"your sum is {sum}")

# que6 Factorial of a number
# n= int(input("please tell your number"))
# fact = 1
# for i in range(1,n+1):
#    fact = fact * i
# print(f"your factorial is {fact}")

# que7 print the sum of all even aaand odd number in a range separately
# n = int(input("tell your number :-"))
# even = 0
# odd = 0
# for i in range(1,n+1):
#     if i % 2 == 0:
#         even = even + i
#     else:
#         odd = odd + i
        
# print(f"your even and odd sum are {even},{odd}")


# que8 print all the factors of number.
# n = int(input("which number factors you want"))
# for i in range(1,n+1):
#     if n%i == 0:
#         print(i)


# que9 accept a number and check if it a perfect number or not.
# n = int(input("please tell your number"))
# sum = 0
# for i in range(1,n):
#     if n%i == 0:
#         sum = sum + i
# if sum == n:
#     print("your number is perfect")
# else:
#    print("not a perfrct number")

# que 10 prime number
# n = int(input("check your number is prime or not :-"))
# count = 0

# for i in range(1,n+1):
#     if n%i == 0:
#         count = count + 1

# if count == 2:
#     print("your number is prime")
# else:
#     print("your number is not prime")



# a = "SHERYIANS"
# b =  ""
# for i in range(len(a)-1,-1,-1):
#     b = b + a[i]
#     print(b)

# sheet ke question
# 2 Take user input and display it back to the user
# n = int(input("please tell your number"))
# print(n)

# 3 Write a program to check if a number is even or odd. 
# n = int(input("please tell your number"))
# even = 0
# odd = 0
# if n%2 == 0:
#     print("even number")
# else:
#     print("odd number")

# 4 Create a program that prints the multiplication table of a given number.
# n = int(input("which table you want"))
# for i in range(1,11):
#     print(f"{n} * {i} = {n * i}")




# while loop 
# separate each digit of a number and print it on the new line.
# a = int(input("tell your number"))
# while a > 0:
#     print(a % 10)
#     a = a//10



# apply reverse 
# a = int(input("tell your number"))
# rev = 0
# while a > 0:
#     rev = rev * 10 + a % 10
#     a = a //10
# print(rev)

#accept a number and check if it is a pallindromic number (if number and its reverse are equal)
# a = int(input("tell your number"))
# copy = a
# rev = 0
# while a > 0:
#    rev = rev * 10 + a % 10
#    a = a //10
# if copy == rev:
#    print("pallindromic number")
# else:
#    print("not a pallindromic number")
   
# game
# import random

# num = random.randint(1,10)
# tries =  0

# while True:

# guess = int(input("please guess your number between 1 to 10 :-"))


# if num == guess:
#     tries +=1
#     print("you are right")

# else:
#     tries +=1
#     print("sorry you are wrong")

#  Write a program to find the largest of three numbers.
# n 





# FUNCTION IN PYTHON
# def hello():
#     print("this is a hello function so I am doing hello")
# hello()


# parameter & argument
# def sum(a,b):
#     print(f"The sum of your number is{a + b}")
# sum(122,3)

# question
# def pallindrome(st):
#     rev = ""
#     for i in range(len(st)-1,-1,-1):
#         rev = rev + st[i]

#     if rev == st:
#      print(f"{st} is a pallindrome")
#     else:
#      print(f"{st} is not a pallindrome")
     
# pallindrome("ram")
# pallindrome("121")



 
# LIST QUESTION
# l = [12,14,13,19,17]

# largest = l[0]
# sec_largest = l[0]

# for i in l:
#     if i > largest:
#         sec_largest = largest
#         largest = i
#     elif i > sec_largest:
#         sec_largest = i
# print(sec_largest, largest)

# a = [12,13,14,15,16]

# for i in range(len(a)-1):
#     if a[i] < a[i+1]:
#         continue
#     else:
#         print("your list is not sorted")
#         break
# else:
#     print("your list is sorted")



#   DICTIONARY IN PYTHON
# d = {10:100,20:200,30:300,40:400}
# d[10] = 100 #updating
# d[50] = 500 # creating
# del d[30] # delecting
# print(d)

# d = {10:100,20:200,30:300,40:400}
# for i in d:
#     print(d[i])

# x = 20.5
# print(type(x))

# x = ["apple", "banana", "cherry"]
# print(type(x))




# x = ("apple", "banana", "cherry")
# print(type(x))


# x = {"name" : "John", "age" : 36}
# print(type(x))

# d1 = {10:100,20:200,30:300}
# d2 = {40:400,50:500,60:600}

# for i in d2:
#     d1[i] = d2[i]
# print(d1)

# d1 = {10:100,20:200,30:300}
# sum = 0
# for i in d1:
#     sum = sum + d1[i]
# print(sum)

# a = [1,1,1,1,1,2,2,2,2,2,3,3,3,4,4,5,5,5,6,6,7,7,7,7,7,7,7,7,7,7,7,7,7,8]
# d = {}
# for i in a:
#     if i in d.keys():
#         d[i] +=1
#     else:
#         d[i] = 1
# print(d)

# d1 = {10:100,20:200,40:300}
# d2 = {40:400,50:500,60:600}

# for i in d2:
#     if i in d1.keys():
#         d1[i] += d2[i]
#     else:
#         d1[i] = d2[i]
# print(d1)



# exception handling
# a = int(input("tell your number :-"))  
# try:
#     print(10/a)

# except Exception as err:
#     print(f"sorry there is an err as{err}")
# print("ok i have done the division")


# age = int(input("tell your age :-"))
# try:

#      if age < 10 or age > 18:
#     raise ValueError("your age must be between 10 and 18\


# age = int(input("tell your age :-"))
# try:
#     if age < 10 or age > 18:
#         raise ValueError("your age must be between 10 and 18")
#     else:
#         print("welcome to the club")
# except Exception as err:
#     print (f"an error occured as{err}")

# print("the club will start soon")

# File handling

