try:

    a = int(input("Enter the first number : "))
    b = int(input("Enter the second number : "))

    print("Write the type of operation you want to perform : \n1.Addition.\n2.Substraction.\n3.Multiplication.\n4.Division.")

    Operation = input("Enter the operation :")

    match Operation:
        case "1":
            print(f"The result is {a+b}")
        case "2":
            print(f"The result is {a-b}")
        case "3":
            print(f"The result is {a*b}")
        case "4":
            print(f"The result is {a/b}")
        case "default":
            print(f"Invalid operation. Please check the values corectly.")

except Exception as e:
    print("Error :", e)
