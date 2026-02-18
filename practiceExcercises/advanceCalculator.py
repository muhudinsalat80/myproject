namba1 = input("Enter first namber : ")
namba2 = input("Enter second number : ")
namba3 = input("Enter the arithmetical operator : ")
namba1 = float(namba1)
namba2 = float(namba2)

if namba3 == "+" :
    answer = namba1 + namba2
    print(answer)
elif namba3 == "-" :
    answer = namba1 - namba2
    print(answer)
elif namba3 == "*" :
    answer = namba1 * namba2
    print(answer)
elif namba3 == "/" :
    answer = namba1 / namba2
    print(answer)
elif namba3 == "%" :
    answer = namba1 % namba2
    print(answer)
elif namba3 == "//" :
    answer = namba1 // namba2
    print(answer)
elif namba3 == "**" :
    answer = namba1 ** namba2
    print(answer)
else :
    print("Invalid operator")