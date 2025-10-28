N = int(input())

isprime = True

for num in range(2, int(N ** (0.5))):
    if N % num == 0:
        isprime = False
        break

if isprime and N != 1:
    print("YES")
else:
    print("NO")
