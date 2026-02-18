num1 = input("Enter first number : ")  # this will give us a string because the input function always returns a string
num2 = input("Enter second number : ")

# to convert the string to a number we can use the int() function
num1 = float(num1)      # this will convert the string to an integer  when the user enter a decimal number it will crush the program because the int() function can only convert whole numbers to integers
num2 = float(num2)      #float() function can be used to convert a string to a decimal number and it can also convert whole numbers to decimal numbers

answer = num1 + num2
print(answer)


