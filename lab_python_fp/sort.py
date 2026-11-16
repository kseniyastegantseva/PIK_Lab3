"""Сортировка чисел по модулю в порядке убывания."""


def absolute_value(number):
    return abs(number)


if __name__ == "__main__":
    data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]

    result = sorted(data, key=absolute_value, reverse=True)
    print(result)

    result_with_lambda = sorted(data, key=lambda number: abs(number), reverse=True)
    print(result_with_lambda)
