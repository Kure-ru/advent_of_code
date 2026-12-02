from collections import Counter
from math import prod

# collections.Counter: dict subclass that counts hashable items.
# Counter(iterable) builds the counts in one pass; missing keys give 0.
# .most_common(n) -> [(item, count), ...] sorted by count descending.
# .most_common() with no n returns all items, so [-3:] gives the least common.

with open("./input.txt") as file:
    counts = Counter (int(line) for line in file)

# top_3 = sorted(counts, key=lambda k: counts[k], reverse=True)[:3]
top_3 = [value for value, _ in counts.most_common(3)]

# least_3 = sorted(counts, key=lambda k: counts[k])[:3]
least_3 = [value for value, _ in counts.most_common()[:-4:-1]]

print(top_3, prod(top_3))
print(least_3, prod(least_3))
