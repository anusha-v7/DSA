# i want to use python for my backend so i am starting my revision for backend 

# def name():
#     print("hello")
# name()

# def name():
#     print("hello")
# name()
# name()      #calling 2times

#with parameters

# def greet(name,aim):
#     print(name)
#     print(aim)
# greet("anusha","software engineer")


#return statement
# def add(a,b):
#     return a+b
# result=add(10,20)
# print(result)

# def mult(a,b):
#     return a*b
# result=mult(2,3)
# print(result)

# return: returns back value to the further Use
# print: prints the function

# def guest(name="guest"):
#     print("welcome",name)
# guest()
# guest("anusha")

#Create a function calculate_area(length, width) that returns the area of a rectangle.

# def area(length,width):
#     return length*width
# result=area(10,20)
# print(result)

# *args= multiple postional argument accept the n number of argument stores them in tuple

# def sum(*args):
#     total =0
#     for num in args:
#         total +=num
#     return total

# print(sum(10,20,30))
# print(sum(5,5,5))


# def student(**kwargs):
#     for key,value in kwargs.items():
#         print(key,":",value)
# student(name="anusha",subject="DSA")

# def student(*args,**kwargs):
#     print("postional",args)
#     print("keyword",kwargs)
# student("anusha","devwloper", age=20,city="nyc")

# lambda : it is a small funtion writen in single line without susing def keyword
#syntax
# lambda arguments: expression

# def square(n):
#     return n*n
# print(square(5))

# square = lambda n: n*n
# print(square(5))

# multiple = lambda a,b: a+b
# print(multiple(10,30))

# map() applies a funtion to every element

# num=[1,2,3,4]
 
# result=list(map(lambda a: a*2,num))
# print(result)

# fliter : select element that satisy a condition 

# num=[1,2,3,4,5,6,7]

# result = list(filter(lambda x:x%2 == 0,num))
# print(result)

#local variable:  a function created inside a function called a locla variable 

# def student():
#     name="anusha"
#     print(name)
# student()

#global variable: created outside a funtion is called global variable 

# name="anusha"
# def student():
#     print(name)

# student()
# print(name)


#nonlocal : used in nested function to modify a variable belonging to nearest enclosing funt

def outer():
    count=10
    def inner():
        nonlocal count
        count = 20
    inner()
    print(count)
outer()

