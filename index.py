rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    # Inner loop for leading spaces
    for j in range(rows - i):
        print(" ", end="")
    
    # Inner loop for stars
    for k in range(i):
        print("*", end="")
    
    # Move to the next line
    print()
