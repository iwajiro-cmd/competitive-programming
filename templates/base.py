#***入力***
n = int(input())
r = float(input())
s , t ,u = input().split()
n, m, l = map(int, input().split())
arr = list(map(int, input().split()))

#***出力***
print("")
print(*arr) #リストを空白区切りで出力
print(' '.join(str(a) for a in arr)) # 空白区切りで出力

#***if文***
cnd1 = True #条件式1
cnd2 = False #条件式2
if cnd1: 
    pass #処理1 （条件式1に当てはまるときに実行）
elif cnd2: 
    pass #処理2 （条件式1に当てはまらず、条件式2に当てはまるときに実行）
else:
    pass #処理3 （条件式1にも条件式2にも当てはまらないときに実行）

#***for文***
for i in range(n):
    pass #処理
    if cnd1:
        break #ループを終了する
    elif cnd2:
        continue #この後の処理をスキップしてループを継続する
for c in s: 
    pass
for i, c in enumerate(s):
    pass

#***リスト***
arr = []
arr = list(map(int, input().split()))
arr = [[0 for _ in range(n)] for _ in range(m)]
arr = [[] for _ in range(n)] 

arr.append(s)
arr.sort() 
arr.sort(key=lambda x: x[1]) #第2要素でソート
arr.reverse()

#***インクリメント**
n += 1
n -= 1

#***アスキー***
ord(c) #文字⇒コード
chr(n) #コード⇒文字
#A(65),a(97)

#キュー、スタック
from collections import deque
q = deque() # キューの初期化
q.append('A') # 要素の追加
first_element = q.popleft() # 要素の取り出し（キュー）
first_element = q.pop() # 要素の取り出し（スタック）

#ヒープ
import heapq  # heapqライブラリのimport
a = [1, 6, 8, 0, -1]
a = [-x for x in a] #最大値を扱う場合
heapq.heapify(a)  # リストを優先度付きキューへ　空の配列の場合は不要
heapq.heappop(a)  # 最小値の取り出し
heapq.heappush(a, -2)  # 要素の挿入
