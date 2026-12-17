# competitive-programming

競技プログラミングで使うPythonの基本構文・サンプルコードと、問題の解答を管理する個人学習用リポジトリです。

## ファイル構成

```text
competitive-programming/
├── README.md
├── .gitignore
├── templates/
│   └── base.py            # Pythonの基本構文・データ構造の参照用サンプル
└── typical problems/
    └── 01-Yokan_Party.py   # Yokan Partyの解答（二分探索）
```

## 基本構文の参照

[templates/base.py](templates/base.py) に、よく使う書き方をまとめています。

- 入力：整数、実数、空白区切りの文字列・整数、整数リスト
- 出力：文字列、リストの空白区切り表示
- 条件分岐：`if`、`elif`、`else`
- ループ：`range`、`enumerate`、`break`、`continue`
- リスト：作成、二次元リスト、追加、ソート、逆順
- 数値・文字：加減算、`ord`、`chr`
- キュー・スタック：`collections.deque`
- ヒープ：`heapq`、符号を反転して最大値を扱う方法

`base.py` は、必要な部分を問題の解答へコピーして使うためのサンプル集です。
各項目は独立した例なので、入力や変数を問題に合わせて調整してください。
たとえば、キューとスタックの取り出し例を続けて実行すると、空になったキューから取り出すことになります。
ファイル全体をそのまま実行する用途には向いていません。

## 解答コード

### 01-Yokan_Party.py

[01-Yokan_Party.py](typical%20problems/01-Yokan_Party.py) は、ようかんを切り分けたときの最短のピースの長さを最大化する問題の解答です。

- `check(x)`：すべてのピースを長さ `x` 以上にできるか、貪欲に切断して判定します。
- 二分探索：実現可能な長さの最大値を探します。
- 計算量：`O(N log L)`。ここで `N` は切断候補の数、`L` はようかん全体の長さです。

入力形式：

```text
N L
K
A_1 A_2 ... A_N
```

`K` は切断回数、`A` は昇順に並んだ切断候補の位置です。
答えとして、最短のピースの長さの最大値を1行に出力します。

リポジトリのフォルダで実行します（PowerShell）：

```powershell
python ".\typical problems\01-Yokan_Party.py"
```

実行後、ターミナルに次の入力例を入力します。

```text
3 34
1
8 13 26
```

出力：

```text
13
```

## VS Codeでの編集・実行

1. このリポジトリのフォルダをVS Codeで開きます。
2. 必要に応じてMicrosoft製の「Python」拡張機能をインストールし、`Python: Select Interpreter` で使用するPythonを選びます。
3. 解答用のPythonファイルを作り、`templates/base.py` から必要なコードをコピーします。
4. `Ctrl + S` で保存します。
5. 右上の「Run Python File」▶で実行し、画面下のターミナルへ入力例を入力します。
6. 出力が期待した答えと一致するか確認します。

新しい解答は、問題名が分かるファイル名で保存します。
典型問題の解答は、`typical problems/01-Yokan_Party.py` のように `typical problems` フォルダへ保存します。

## GitHubへの保存

1. `Ctrl + S` でファイルを保存します。
2. `Ctrl + Shift + G` で「ソース管理」を開き、このリポジトリを確認します。
3. 変更内容を確認し、保存したいファイルの横の「＋」を押します。
4. メッセージ欄に「二分探索の解答を追加」など、変更内容を入力します。
5. 「Commit（コミット）」を押して、PC内の変更履歴へ保存します。
6. 「Push（プッシュ）」または「変更の同期」を押して、GitHubへ反映します。

コミットメッセージが空の場合は、コミットできません。
ファイル一覧の `A` は追加、`M` は変更、`D` は削除を表すので、保存前に確認してください。

GitHub側でREADMEやコードを更新した場合は、VS Codeのソース管理メニューから「Pull（プル）」を実行してPCへ取り込みます。
PC側の編集中の変更は先にコミットし、取り込んだ後に次の編集を始めると進めやすくなります。

## Gitで管理しないファイル

[.gitignore](.gitignore) で、Pythonの生成ファイル、仮想環境、`.env` などのローカル設定と、リポジトリ直下の次の作業用ファイルを除外しています。

- `main.py`
- `input.txt`
- `output.txt`

GitHubに残したい解答は、`typical problems/01-Yokan_Party.py` のように問題名が分かる名前で保存してください。
