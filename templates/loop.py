"""入力不要のループ例。実行すると各例の結果を表示する。"""


def REP(n):
    """0からn-1まで。例: for i in REP(n):"""
    return range(n)


def main():
    n = 3

    # 0始まり: 0, 1, 2
    for i in REP(n):
        print(i)

    # 1始まり: 1, 2, 3
    for i in range(1, n + 1):
        print(i)

    # 逆順: 2, 1, 0
    for i in range(n - 1, -1, -1):
        print(i)

    # 添字と値: 0 10 / 1 20 / 2 30
    values = [10, 20, 30]
    for i, value in enumerate(values):
        print(i, value)

    # 条件に合う要素をリストにする: [2, 4]
    numbers = [1, 2, 3, 4, 5]
    evens = [value for value in numbers if value % 2 == 0]
    print(evens)


if __name__ == "__main__":
    main()
