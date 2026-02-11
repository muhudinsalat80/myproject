#list of dictionaries
students = [
    {"name": "Alice", "age": 20},
    {"name": "Bob", "age": 22},
    {"name": "Charlie", "age": 21}
]

# printing the list of dictionaries
print(students)


#add a subject to each student dictionary

students[0]["subject"] = "Math"
students[1]["subject"] = "Science"
students[2]["subject"] = "English"

print(students)


#remove a subject
del students[0]["subject"] # this will remove the "subject" key-value pair from the second student dictionary
print(students)