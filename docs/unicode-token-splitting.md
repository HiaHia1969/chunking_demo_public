# 日本語テキストで TokenTextSplitter が壊れる問題と対策

## 概要

`TokenTextSplitter` をデフォルト設定で使うと、日本語などのマルチバイト文字を含むテキストでチャンク文字列が壊れることがあります。  
実際に `�`（replacement character）が混入し、Embedding 品質と検索精度に悪影響を与えます。

本リポジトリでは、`src/splitters.py` の `token_splitter()` を修正し、トークン長ベースの分割を維持しながら Unicode を壊さない実装に置き換えました。

## 何が起きるか

### 症状

- チャンク内に `�` が混入する
- 単語や文が不自然に欠ける
- 類似検索の一致率が落ちる（意味ベース検索でノイズ化）

### 再現例

`TokenTextSplitter(chunk_size=25, chunk_overlap=0)` で日本語文を分割すると、以下のような破損が発生します。

```text
...制御する�
�計判断です。
```

## 原因

`TokenTextSplitter` はトークン境界を優先して分割しますが、マルチバイト文字を含む文字列では、分割後の文字列再構成時に文字境界が崩れるケースがあります。  
その結果、UTF-8 として無効な並びが `�` として表示されます。

## 対策（今回の修正）

`TokenTextSplitter` ではなく、`CharacterTextSplitter.from_tiktoken_encoder(...)` を使用します。  
これにより、**トークン長でサイズ制御しつつ、文字列としては安全に分割**できます。

### 変更前

```python
def token_splitter(chunk_size: int, chunk_overlap: int):
    return TokenTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
```

### 変更後

```python
def token_splitter(chunk_size: int, chunk_overlap: int):
    return CharacterTextSplitter.from_tiktoken_encoder(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separator="",
        keep_separator=False,
    )
```

実装箇所: `src/splitters.py:9`

## 検証結果

- `uv run python -m demos.demo2_token_vs_recursive` で確認
- 修正後は `�` が出力されないことを確認
- `uv run ruff check src/splitters.py` で lint も問題なし

## 実務でのガイドライン

1. 日本語・中国語・韓国語を扱う場合、`TokenTextSplitter` のデフォルト利用は避ける
2. トークン数管理が必要なら `from_tiktoken_encoder` 系を優先する
3. 分割後チャンクに `�` がないかを CI か検証スクリプトでチェックする
4. RAG 検証時は「検索結果の文字化け有無」を必ず観測項目に入れる

## 参考

- `src/splitters.py`
- `demos/demo2_token_vs_recursive.py`
