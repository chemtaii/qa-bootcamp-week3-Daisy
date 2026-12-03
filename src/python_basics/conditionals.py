#If/Else statements are used to decide to do something based on whether something is true or false
x = 10
y = 12

#Comparison operators (==, !=, >, <, >=, <=) are used to compare values
if x > y:
    print(f'{x} is greater than {y}')
elif x == y :
    print(f'{x} is equal to {y}')
else:
    print(f'{y} is greater than {x}')

#Nested if
# if x > 2:
#     if x <= 15:
#         print(f'{x} is greater than 2 and less than or equal to 15')

#a cleaner way to do a nested if is by using and
#Logical operators (and, or, not) are used to combine conditional statements

#and
if x > 2 and x <= 15:
    print(f'{x} is greater than 2 and less than or equal to 15')


#or
if x > 2 or x <= 9:
    print(f'{x} is greater than 2 or less than or equal to 15')
#not
if not(x==y):
    print(f'{x} is not equal to {y}')

#Membership operators (not, not in) are used to test if a sequence is presented in an object
numbers = [1,2,3,4,5,10]

#in
if x in numbers:
    print(x in numbers)

#not in
if y not in numbers:
    print(y not in numbers)

#Identity operators (is, is not) compare whether objects are the same with the same memory location
#is
if x is y:
    print(x is y)

#is not
if x is not y:
    print(x is not y)