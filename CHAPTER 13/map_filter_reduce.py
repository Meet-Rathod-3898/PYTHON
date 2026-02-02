# map 
nums = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x*x, nums))
print(squares)

# filter

nums = [1, 2, 3, 4, 5, 6]

evens = list(filter(lambda x: x % 2 == 0, nums))
print(evens)

# reduce

from functools import reduce

nums = [1, 2, 3, 4, 5]

total = reduce(lambda x, y: x + y, nums)
print(total)

