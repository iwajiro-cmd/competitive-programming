"""整数1個を入力し、正負・ゼロと偶奇を表示する。例: -3 → negative / odd。"""

import sys


def main():
    n = int(sys.stdin.readline())

    if n > 0:
        print("positive")
    elif n == 0:
        print("zero")
    else:
        print("negative")

    if n % 2 == 0:
        print("even")
    else:
        print("odd")


if __name__ == "__main__":
    main()
