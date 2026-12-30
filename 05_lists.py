ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.insert(1, 19)
ages.insert(10, 26)
ages.sort()
mid_age = sum(ages) / len(ages)
median = 26 - 19
value = abs(19 - mid_age) > abs(26 - mid_age)
print(ages)
print(mid_age)
print(median)
print(value)