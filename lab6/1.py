n = int(input())
numbers = map(int, input().split())

print(sum(x**2 for x in numbers))