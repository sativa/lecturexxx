# 打印等腰三角形
n = 5  # 三角形的行数

for i in range(1, n + 1):
    # 打印前面的空格
    spaces = ' ' * (n - i)
    # 打印星号
    stars = '*' * (2 * i - 1)
    print(spaces + stars)

