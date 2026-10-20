N = int(input("Enter N: "))

for i in range(N):
    row = ""

    for j in range(N):
        if j % 2 == 0:
            row = row + "0"
        else:
            row = row + "1"

    print(row)