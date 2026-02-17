def function (a , b = 1 , operator = "all") :
   """This function takes two numbers as input and returns their sum, difference, and product
   parameters nb 
   the following is what the function does
   1. it calculates the sum of a and b
   2. it calculates the difference of a and b
   3. it calculates the product of a and b"""
   results = {
    "add": a + b,
    "diff": a - b,
    "product": a * b,
    "division": a / b if b != 0 else None,
    "power": a ** b,
    "modulo": a % b if b != 0 else None,
    "floor_division": a // b if b != 0 else None


   }
   if operator == "all":
    return results
    return results.get(operator, "Invalid operator")   

 


  
print(function(10, 5))

