def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]

    seq = [0, 1]
    for i in range(2, n):
        seq.append(seq[i - 1] + seq[i - 2])
    return seq

if __name__ == '__main__':
    count = 50
    fib_sequence = fibonacci(count)
    print('斐波那契数列（前 {} 项）：'.format(count))
    print(fib_sequence)



