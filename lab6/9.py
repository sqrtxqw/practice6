n = int(input())
keys = input().split()
values = input().split()
query = input()

dictionary = dict(zip(keys, values))

print(dictionary.get(query, "Not found"))