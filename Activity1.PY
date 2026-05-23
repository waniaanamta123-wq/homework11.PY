rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * i)
print("The mirrored image will be somthing like: ")
for i in range(1, rows + 1):
    print("*" * i)