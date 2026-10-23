# Print pairs and products only when the product is even.
n=int(input("enter your : "))
for i in range(1,n):
    for j in range(1,n):
        product = i * j
        if product % 2 == 0:
            print(i, j, product)
