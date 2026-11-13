# ONE
lst = [1, 2, 2, 3, 4, 4, 5]
unique = []

for i in lst:
    if i not in unique:
        unique.append(i)

print(unique)

# TWO
fruits = {'apples', 'bananas', 'cherries'}
fruits.add('dragonfruit')
fruits.update(['elderberry', 'fig'])
print(fruits)

# THREE
colors = {"red", "green", "blue", "yellow"}

colors.remove("green")
colors.discard("purple")

print(colors)

# FOUR
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print(set_a.union(set_b))

print(set_a.intersection(set_b))

print(set_a.difference(set_b))

# FIVE
event1 = ["alice@example.com", "bob@example.com", "charlie@example.com"]
event2 = ["bob@example.com", "david@example.com", "charlie@example.com"]

set_a = set(event1)
set_b = set(event2)

all_students = set_a.union(set_b)
print(all_students)

both_events = set_a.intersection(set_b)
print(both_events)
