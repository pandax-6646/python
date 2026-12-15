# a = {1, 2, 3}
# b = {3, 4, 5}

# # print(a & b)
# print(a.issubset(b))


# aa = {"apple": "red", "banana": "yellow", "cherry": "red"}
# bb = [111, 222, 333]

# c = [f'{a}-{index}-{b}' for (index, (a, b)) in enumerate(zip(aa, bb))]

# print(c)


# persion = {
#   "name": "John",
#   'age': 30,
#   'city': "New York",
#   'size': 180
# }

# nums = [3, 1, 4, 1, 5]


# print(persion.keys())

# print(sorted(nums))

# age = 17
# type = '成年' if age >= 18 else '未成年'

# print(type)


# for i in range(15):
#     if i == 10:
#         continue
#     else:
#         print("循环正常结束", i)
# else:
#     print("循环被break中断")

# for i in range(1, 10):
#   for j in range(1, 10):
#     print(f"{i}x{j}={i*j}", end="\t")
#   print()


# nums = [1, 2, 3, 4]
# for n in nums:
#     if n % 2 == 0:
#         nums.remove(n)
#         print("删除的元素", n)
#     print("当前元素", n)

# print("最终列表", nums)


# nums1 = [n for n in nums if n % 2 == 0]

# print("最终列表", nums1)
# a = 1


# def introduce(num):
#     num = 2

#     return num + 100


# a = introduce(a)
# print(a)


# aa = [("john", 90), ("tim", 65), ("bob", 89)]

# aa.sort(key=lambda x: x[0])
# print(aa)

# squares = [f"[{x} * {x}]" for x in range(1, 9)]
# print(squares)


# result = ["偶数" if x % 2 else "奇数" for x in range(1, 5)]
# print(result)

# aa = [(x, y) for x in range(1, 8) for y in range(8, 18)]
# print(aa)


aa = (x for x in range(10))
print(sum(aa))
