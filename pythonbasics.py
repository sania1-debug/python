print("Hello Its me Sania khan!")
print("I am Learning Python Programming language!")
#These 1'2 print statement are basically print sepreatelly


print("Hello Its me Sania khan!" , "I am Learning Python Programming Language!")
#The 4 print statement is basically print together bcz we use comma(,) to print together

#data types :- Integer, Float, String, Boolean, none
#now we will see the use of variable in python programming language
name = "Sania Khan"
age = 20
Number = 10.6
print("name")
print("age")
print("Number")
#these 2 print statement are basically print the variable name and age but it will not print the value of variable,
#because we use double quotes("") to print the variable name and age 

print(name)
print(age)
print(Number)

""" now these 2 print statement will print the value of variable name and 
age because we don't use double quotes("") to print the variable name and age
"""


 #now we will use these statements in one print statement to print the value of variable name and age
print("My name is", name)
print("My age is", age)

#these 2 print statement in one line
print("My name is", name, "and my age is", age)

#we can also asign variable into same variable
age2 = age
print("My age is", age2)

#now we have learn type of variable in python programming language
print(type(name))
print(type(age))
print(type(age2))
print(type(Number))

age = 20
old = False
a = None
print(type(age))
print(type(old))
print(type(a))

#now we will do addition and subtraction of two variable in python programming language
a = 500
b = 400
sum = a+b
print("The sum of a=500 and b=400 is", sum)
sub = a-b
print("The subtraction of a=500 and b=400 is", sub)

