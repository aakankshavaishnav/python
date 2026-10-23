# Print SPECIAL for i==j, PAIR for i+j==N, otherwise NORMAL. Decide condition priority carefully.

N = int(input())

for i in range(N):
	for j in range(N):
		if i == j:
			print("SPECIAL", end=" ")
		elif i + j == N:
			print("PAIR", end=" ")
		else:
			print("NORMAL", end=" ")
	print()

