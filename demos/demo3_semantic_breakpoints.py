from src.splitters import markdown_header_splitter, recursive_splitter

# Markdownで構造化されたドキュメント例
MARKDOWN_DOC = """
# システム設定ガイド

## 1. A部品の設定

### 基本設定
A部品の設定方針は次の通りです。
基本は「X=ON」とする。

### 例外設定
ただし、Bモードの場合は例外で、X=OFFとする。
この例外は、Cの条件を満たす場合のみ適用される。

## 2. 認証設定

### OAuth設定
client_idとclient_secretを環境変数に設定してください。

### APIキー
APIキーは管理画面から発行できます。
"""

# 構造なしの平文ドキュメント
PLAIN_DOC = """
システム設定ガイド

A部品の設定

基本設定
A部品の設定方針は次の通りです。
基本は「X=ON」とする。

例外設定
ただし、Bモードの場合は例外で、X=OFFとする。
この例外は、Cの条件を満たす場合のみ適用される。

認証設定

OAuth設定
client_idとclient_secretを環境変数に設定してください。

APIキー
APIキーは管理画面から発行できます。
"""


def main():
    print("\n" + "="*80)
    print("デモ3：構造認識（レイアウト解析）に寄せると何が嬉しいか")
    print("="*80)
    print("\n【説明】")
    print("Markdown/HTMLなどの構造情報を活用すると、見出し単位で自然に分割でき、")
    print("意味的なまとまりを保ちながらチャンキングできる。")
    print("="*80)

    # パターン1: 構造なし（普通のRecursive分割）
    print("\n【パターン1】構造なし文書を普通に分割（Recursive）")
    print("-" * 80)
    plain_splitter = recursive_splitter(chunk_size=100, chunk_overlap=0)
    plain_chunks = plain_splitter.split_text(PLAIN_DOC)

    print(f"結果: {len(plain_chunks)}個のチャンクに分割")
    for i, chunk in enumerate(plain_chunks, 1):
        print(f"\n--- Chunk {i} ({len(chunk)}文字) ---")
        print(chunk)

    print("\n[NG] 問題点:")
    print("  - 見出しと本文が混在したり、中途半端な位置で切れる")
    print("  - 『A部品の設定』というトピックがバラバラに分散")
    print("  - 検索時に文脈が不完全で精度が低下")

    # パターン2: 構造認識（Markdown Header分割）
    print("\n" + "="*80)
    print("\n【パターン2】Markdown構造を活用（Header認識分割）")
    print("-" * 80)

    # 見出しレベルで分割
    headers_to_split_on = [
        ("#", "Header 1"),
        ("##", "Header 2"),
        ("###", "Header 3"),
    ]
    md_splitter = markdown_header_splitter(headers_to_split_on)
    md_chunks = md_splitter.split_text(MARKDOWN_DOC)

    print(f"結果: {len(md_chunks)}個のチャンクに分割（見出し単位）")
    for i, doc in enumerate(md_chunks, 1):
        metadata = doc.metadata
        content = doc.page_content
        print(f"\n--- Chunk {i} ---")
        print(f"メタデータ: {metadata}")
        print(f"内容 ({len(content)}文字):\n{content}")

    print("\n[OK] メリット:")
    print("  - 見出し構造に基づいて意味的なまとまりで分割")
    print("  - メタデータ（階層情報）が付与され、検索の文脈理解が向上")
    print("  - 『A部品の設定』『認証設定』など、トピックごとに完結")
    print("  - フィルタリングや階層的な検索が可能")

    print("\n" + "="*80)
    print("【結論】")
    print("-" * 80)
    print("構造情報（Markdown/HTML）を活用することで:")
    print("")
    print("1. 意味的に自然な境界で分割 → 検索精度向上")
    print("2. メタデータ（見出し階層）の保持 → 文脈理解の向上")
    print("3. トピック単位での完結性 → 取りこぼし削減")
    print("4. 階層フィルタリング → 詳細度の制御が可能")
    print("")
    print("ドキュメントに構造があるなら、それを活かさない手はない！")
    print("="*80)


if __name__ == "__main__":
    main()
