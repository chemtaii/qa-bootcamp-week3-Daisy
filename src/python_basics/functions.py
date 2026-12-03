#Function - a block of code that only runs when called

#Create a function
def sayHello(name):
    print(f'Hello {name}')

sayHello('Daisy')

#Return values
def getSum(num1, num2):
    total = num1 + num2
    return total

num = getSum(3,4)
print(num)

#lamba function - small anonymous function
#can take any number of arguments but can only have one expression 
getSum = lambda num1, num2 : num1 + num2

print(getSum(20, 6))