student = {
    "name": "John Doe",
    "age": 20,
    "major": "Computer Science"
}

#adding a new key-value pair to the dictionary
student["gpa"] = 3.5
print(student)

#UPDATING EXISTING KEY-VALUE PAIR
student["age"] = 21
print(student)

#RETRIEVING A VALUE FROM THE DICTIONARY USING A KEY
student["name"] = "Jane Doe"
print(student["name"])

student.get("major") # this will return "Computer Science"
print(student.get("major"))


#deleting a key-value pair from the dictionary
del student["gpa"]
print(student)

student.pop("age") # this will remove the "age" key-value pair from the dictionary and return the value
print(student)