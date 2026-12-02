import collections

with open("input.txt", "r") as f:
    test_input = f.read()

nums = [int(n) for n in test_input.split("\n")]

cnt = collections.Counter();

for num in nums:
    cnt[num] += 1

top3 = collections.Counter(nums).most_common(3)

print(top3)

total = 1
for index, counter in enumerate(top3):
    total *= counter[0]

print(total)

bottom3 = collections.Counter(nums).most_common()[-3:]
print(bottom3)

part2 = 1
for index, counter in enumerate(bottom3):
    part2 *= counter[0]

print(part2)