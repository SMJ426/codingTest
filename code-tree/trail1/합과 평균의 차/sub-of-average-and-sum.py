a = list(map(int, input().split()))

print(sum(a))
print(int(sum(a) / len(a)))
print(int(sum(a) - sum(a) / len(a)))