#Write a program for the reverse pyramid
rows = int(input("Enter number of rows: "))

# Outer loop starts at 'rows' and decrements by 1 down to 1
for i in range(rows, 0, -1):
    # Inner loop 1: Prints the leading spaces to align the pyramid
    for j in range(0, rows - i):
        print(" ", end="")
    
    # Inner loop 2: Prints the stars for the current row
    for k in range(0, 2 * i - 1):
        print("*", end="")
        
    # Move to the next line after completing a row
    print()
