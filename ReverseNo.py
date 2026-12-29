A = 8765

D1 = A % 10
A = A // 10

D2 = A % 10
A = A // 10

D3 = A % 10
A = A // 10

D4 = A % 10

total = D1 +D2 + D3 + D4
print("Sum:", total)
