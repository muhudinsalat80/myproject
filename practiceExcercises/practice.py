

character_name = "mohamed"
character_age = "35"


print("there was a man called " + character_name)
print("he was " + character_age + " years old ")
print("he really liked the name " + character_name)
print("but he didn't like being " + character_age  +  " years old")


# working with a string
phrase = "giraffe academy"
print(phrase)

#concatenation or combining strings
print(phrase + " is cool")

#string functions
#to change it to uppercase
print(phrase.upper())

#to change it to lowercase
print(phrase.lower())

# to confirm if the string is in uppercase or not
print(phrase.isupper())

# to confirm if the string is in lowercase or not
print(phrase.islower())

# to find out how many characters are in the string
print(len(phrase))

# grabbing a specific character in the string
print(phrase[0])

# to find the index of a specific character in the string
print(phrase.index("a"))

# to replace a specific character in the string with another character
print(phrase.replace("o", "a"))

print(phrase.replace("giraffe" , "elephant"))



# working with numbers
# to do basic math
#addition
print(3 + 4)

#subtraction
print(10 - 2)

#multiplication
print(5 * 6)

#division
print(10 / 2)

# to find out the modulus or the remainder of a division
print(10 % 3)   # this will give us 1 because 10 divided by 3 is 3 with a remainder of 1

# to find out the exponent of a number
print(2 ** 3)   # this will give us 8 because 2 to the power of 3 is 8  

# to find out the floor division of a number(this will give us the quotient without the remainder)
print(10 // 3)   # this will give us 3 because 10 divided

# finding out the absolute value of a number
print(abs(-5))   # this will give us 5 because the absolute value of -5 is 5


# to find out the maximum number between two numbers
print(max(3, 7))   # this will give us 7 because 7 is greater than 3

# to find out the minimum number between two numbers
print(min(3, 7))   # this will give us 3 because 3 is less than 7

# to round a number to the nearest integer
print(round(3.7))   # this will give us 4 because 3.7 is closer to 4 than it is to 3

# to find power of a number
print(pow(2, 3))   # this will give us 8 because 2 to the power of 3 is 8   






# getting input from the user

#name  = input("Enter name :")
#age = input("Enter your age : ")
#print("Asalam aleykum " + name + "!" + " you are " + age + " years old")



#working with a list

friends = ["mohamed", "ahmed", "ali", "hassan"]
print(friends)

# to access a specific element in the list
print(friends[0])   # this will give us "mohamed" because it

#modifyinng a list
friends[0] = "mohudinsalat"
print(friends)


#list functions

names = ["mohamed", "ahmed", "ali", "hassan"]
favorite_numbers = [1, 2, 3, 4, 5]

# adding the two lists together
#method 1
print(names + favorite_numbers)   # this will give us a new list that contains all the
#method 2
names.extend(favorite_numbers)   # this will add the elements of the favorite_numbers list to the names list
print(names)

# adding an element to a list
names.append("mohudinsalat")   # this will add "mohudinsalat" to the end of the names list
print(names)

friends_names = ["mohamed", "ahmed", "ali", "hassan"]

#adding an element in the middle of the list using index
friends_names.insert(2, "mohudinsalat")   # this will add "mohudinsalat" at index 2 in the friends_names list
print(friends_names)

# removing an element from a list
friends_names.remove("mohudinsalat")   # this will remove "mohudinsalat" from the friends_names list
print(friends_names)

# to clear the list
friends_names.clear()   # this will remove all the elements from the friends_names list
print(friends_names)

favorite_names = ["mohamed", "ahmed", "ali", "hassan"]

#removing the last element fro the list
favorite_names.pop()   # this will remove the last element from the favorite_names list
print(favorite_names)

# to find out the index of a specific element in the list
print(favorite_names.index("ali"))   # this will give us 1 because "ali" is at index 1 in the favorite_names list

print(favorite_names.index("ahmed"))   # this will give us an error because "khaled" is not in the favorite_names list

#counting the number of times an element appears in the list
print(favorite_names.count("mohamed"))   # this will give us 1 because "mohamed" appears once in the favorite_names list

# sorting a list in alphabetical order
favorite_names.sort()   # this will sort the favorite_names list in alphabetical order
print(favorite_names)



lucky_numbers = [4, 8, 15, 16, 23, 42]
# sorting a list in ascending order
lucky_numbers.sort()   # this will sort the lucky_numbers list in ascending order
print(lucky_numbers)


#reversing a list
lucky_numbers.reverse()   # this will reverse the order of the lucky_numbers list
print(lucky_numbers)

#taking a copy of a list
lucy_numbers2 = lucky_numbers.copy()   # this will create a new list called lucy_numbers2 that is a copy of the lucky_numbers list
print(lucy_numbers2)


#tuples - they use round bracket 
#they are immutable which means that we cannot change the elements in a tuple after we have created it

#example of a tuple
coordinates = (4, 5)
print(coordinates)

# accessing the tuple using index

print(coordinates[1])   # this will give us 5 because it is the element at index 1 in the coordinates tuple



"""FUNCTIONS - is a collection of code which performs a specific task
in a function we use keyword called def to define the function
name function using lowercase 
if the name has two or more words we can use an underscore to separate the words"""

def say_hi(name , age):
    print("hello " + name + " you are " + age + " years old")
say_hi("mohamed", "25")   # this will call the say_hi function and execute the code inside it
say_hi("ahmed", "30")   # this will call the say_hi function and execute the code inside it
say_hi("ali", "35")   # this will call the say_hi function and execute


def employee(name , salary):
    return name + " earns " + salary  + " ksh per month"
    print("this will not be printed because it is after the return statement")

print(employee("mohamed", "100"))  # this will call the employee function and execute the code inside it
print(employee("ahmed", "150"))  # this will call the employee function and execute


#if statements - is a block of code that will only be executed if a certain condition is true


is_sunny = False
is_windy = False

if is_sunny and is_windy:
    print("it is a sunny and windy day")
elif is_sunny and not is_windy:
    print("it is a sunny day")
elif not is_sunny and is_windy:
    print("it is a windy day")
elif  is_sunny or  is_windy:
    print("it is a hot day")
else:
    print("it is a cloudy day")


    #if statements with comparison operators

    def my_function(num):
        if num > 0:
            return "the number is positive"
        elif num < 0:
            return "the number is negative"
        else:
            return "the number is zero"  
    print(my_function(5))   # this will call the my_function and execute the code inside it
    print(my_function(-3))   # this will call the my_function and execute the code inside it
    print(my_function(0))   # this will call the my_function and execute