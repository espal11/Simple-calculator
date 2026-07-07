print("This is a simple calculator program")

print("(1) addition")
print("(2) subtraction")
print("(3) multiplication")
print("(4) division")

input1 = int(input("What operation do you want to perform?"))

if input1 == 1:
    A = int(input("What do you want to add"))
    B = int(input("What is your second number"))

    print(" A + B =", A + B)
elif input1 == 2:
    A = int(input("What do you want to subtract"))
    B = int(input("What is your second number"))

    print(" A - B =", A - B)
elif input1 == 3:
    A = int(input("What do you want to multiply"))
    B = int(input("What is your second number"))

    print(" A * B =", A * B)
elif input1 == 4:
    A = int(input("What do you want to divide"))
    B = int(input("What is your second number"))

    print(" A / B =", A / B)