def calculate_numbers(a, b=1, operation="all"):
    """
    Perform mathematical operations on two numbers.
    
    Parameters:
    a (int/float): First number (required)
    b (int/float): Second number (default: 1)
    operation (str): Which operation to perform (default: "all")
                     Options: "sum", "diff", "prod", "div", "pow", "all"
    
    Returns:
    dict: Results of requested operations
    """
    results = {}
    
    if operation in ["sum", "all"]:
        results["sum"] = a + b
    if operation in ["diff", "all"]:
        results["difference"] = a - b
    if operation in ["prod", "all"]:
        results["product"] = a * b
    if operation in ["div", "all"] and b != 0:
        results["quotient"] = a / b
    if operation in ["pow", "all"]:
        results["power"] = a ** b
        
    return results

print(calculate_numbers(10, 5))