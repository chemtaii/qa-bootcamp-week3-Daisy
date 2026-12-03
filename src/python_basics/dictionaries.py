#Dictionary - a collection that is changeable, indexed and unordered
#No duplicate entries

#Creating a dictionary
person = {
    'first_name': 'Jane',
    'last_name': 'Doe',
    'age': 30
}

#Using a constructor
person2 = dict(first_name='Claire', last_name='Montgomery', age=55)

#Get value
print (person['first_name'])
print (person2, type (person2))
print (person.get('last_name'))

#Add key value
person['phone'] = '0711223344'

print (person)

#Getting dict keys
print (person.keys())

#Getting dict items
print (person.items())

#Copying a dict
person3= person2.copy()
person3['city'] = 'Boston'

print(person3)

#Removing an item
del(person['age'])
person.pop('phone')
print (person)

#Clearing
person.clear()
print(person)

#Get length
print(len(person2))

#List of dictionaries
people = [
    {'name': 'Martha', 'age': 30},
    {'name': 'Jacob', 'age': 54},
]

print(people[1]['name'])