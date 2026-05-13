def print_isosceles_triangle(height):
    for i in range(height):
        spaces = ' ' * (height - i - 1)
        stars = '*' * (2 * i + 1)
        print(spaces + stars)


if __name__ == '__main__':
    height = 5
    print(f'等腰三角形，高度 = {height}')
    print_isosceles_triangle(height)



