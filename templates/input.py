"""1行ずつ読み取る入力関数。必要な関数を提出ファイルへコピーする。"""

import sys


def I():
    """整数1個。例: n = I()"""
    return int(sys.stdin.readline())


def MI():
    """複数の整数（map）。例: n, m = MI()"""
    return map(int, sys.stdin.readline().split())


def LI():
    """整数リスト。例: a = LI()"""
    return list(map(int, sys.stdin.readline().split()))


def LS():
    """空白区切りの文字列リスト。例: words = LS()"""
    return sys.stdin.readline().split()


def S():
    """改行だけを除去した文字列。例: s = S()"""
    return sys.stdin.readline().rstrip("\r\n")
