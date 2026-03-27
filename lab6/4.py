n = int(input())
array_a = list(map(int, input().split()))
array_b = list(map(int, input().split()))
dot_product = 0

for a, b in zip(array_a, array_b):
    dot_product += a * b

print(dot_product)