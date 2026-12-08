# competitive-programming

競技プログラミングで使うPythonのテンプレート・サンプルコード集です。
個人学習用の非公開リポジトリとして、必要なコードを少しずつ追加していきます。

## フォルダ構成

```text
competitive-programming/
├── README.md
├── .gitignore
└── templates/
    ├── template.py   # 提出用テンプレート
    ├── input.py      # 入力関数
    ├── loop.py       # ループ・enumerate・条件による絞り込み
    └── condition.py  # 条件分岐
```

各Pythonファイルは標準ライブラリだけを使い、単独で利用できます。

## 提出用テンプレートの使い方

1. `templates/template.py` をコピーして `main.py` を作ります。
2. `solve()` の `pass` を問題の処理に置き換えます。
3. 問題の入力例で実行し、出力例と一致するか確かめます。
4. `main.py` の内容を提出します。

リポジトリのフォルダで実行する例（PowerShell）：

```powershell
Copy-Item templates/template.py main.py
python main.py
```

`main.py` は作業用としてGitの管理対象から除外しています。
解答を保存するときは、たとえば `solutions/abc001/a.py` へコピーします。
`solutions` フォルダは最初の解答を保存するときに作成してください。

## 入力関数

`templates/input.py` と提出用テンプレートには次の関数を用意しています。

| 関数 | 読み取る内容 | 使用例 |
| --- | --- | --- |
| `I()` | 1行の整数1個 | `n = I()` |
| `MI()` | 1行の複数の整数（map） | `n, m = MI()` |
| `LI()` | 1行の整数リスト | `a = LI()` |
| `LS()` | 1行の空白区切りの文字列リスト | `words = LS()` |
| `S()` | 1行の文字列（改行だけ除去） | `s = S()` |

各呼び出しは1行を読みます。`MI()` は一度だけ取り出せるため、
繰り返し使う値を保存する場合は `LI()` を使ってください。
行の途中や複数行にまたがる入力は、問題の入力形式に合わせて処理します。

入力例：

```text
3
2 5
10 20 30
apple banana
hello world
```

対応する読み取り方：

```python
n = I()        # 3
x, y = MI()    # 2, 5
a = LI()       # [10, 20, 30]
words = LS()   # ["apple", "banana"]
s = S()        # "hello world"
```

提出するときは、必要な関数を提出ファイルに含めます。
このリポジトリ内の別ファイルをインポートする必要はありません。

## 基本サンプルの実行

```powershell
python templates/loop.py
python templates/condition.py
```

`loop.py` は入力不要です。0始まり・1始まり・逆順の繰り返し、
添字と値の取り出し、偶数の絞り込みを表示します。

`condition.py` は整数を1個入力すると、正負・ゼロと偶奇を表示します。
たとえば `-3` を入力すると、次のように表示します。

```text
negative
odd
```

## コードを増やすとき

- ファイルの先頭に用途、入力形式、使い方をコメントで書きます。
- アルゴリズムを追加するときは、計算量と注意点も記録します。
- 二分探索や探索処理は `algorithms/`、数論は `math/`、データ構造は
  `data_structures/` など、必要になった時点でフォルダを追加します。
- 変更内容が分かる短いメッセージでコミットします。

コードを使う前に、提出先で利用できるPythonのバージョンと問題の制約を確認してください。
