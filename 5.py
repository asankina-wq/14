from collections import defaultdict

n = int(input())

tree = defaultdict(list)

for _ in range(n):
    parent, child = input().split()
    tree[parent].append(child)


def count_descendants(person):
    total = 0

    for child in tree[person]:
        total += 1
        total += count_descendants(child)

    return total


name = input().strip()

print(count_descendants(name))