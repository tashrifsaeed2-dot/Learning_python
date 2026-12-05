point = (3, 7, 12)

print(point)
print(len(point))
print(type(point))
print(point[1])

# point[1] = 99

# 1. Litheral, with parenthesis
rgb = (244, 0 , 128)
print(rgb)

# 2.The parenthesis are optional the comma is what matters
rgb = 244, 0, 128
print(rgb)

# 3.Empty tuple
empty = ()
print(empty)

# 4.From another eterable with tuple
letters = tuple ("abc")
print(letters)
nums = tuple([1, 2, 3])
print(nums)
nums2 = tuple(range(4))
print(nums2)

# 5.One item tuple nedd atrailing comma
single = (5,)
not_a_tuple = (5)

print(type(single))
print(type(not_a_tuple))