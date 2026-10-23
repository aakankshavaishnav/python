for row in range(4):
	for column in range(4):
		print("E" if (row + column) % 2 == 0 else "O", end=" " if column < 3 else "")
	print()
