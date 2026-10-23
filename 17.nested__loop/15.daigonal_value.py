N = int(input())

for i in range(N):
	for j in range(N):
		print(1 if row == column else 0, end=" " if column < N - 1 else "")
	print()
