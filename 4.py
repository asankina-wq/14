n = int(input())

shape_dict = {}

for _ in range(n):
    parts = input().split()
    shape = parts[0]
    objects = parts[1:]

    for obj in objects:
        shape_dict[obj] = shape

word = input().strip().replace(".", "")

print(shape_dict[word])