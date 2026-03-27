n = int(input())
numbers = map(int, input().split())

even_count = len(list(filter(lambda x: x % 2 == 0, numbers)))

print(even_count)