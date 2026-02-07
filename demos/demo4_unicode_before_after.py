from langchain_text_splitters import TokenTextSplitter

from src.splitters import token_splitter

TEXT = """
RAGのチャンキングは単なる分割ではありません。
検索精度と文脈保持、さらにコストとレイテンシのトレードオフを制御する設計判断です。
例えば、条件・例外・参照が多い仕様書では、文脈の断片化が致命的になります。
"""


def legacy_token_splitter(chunk_size: int, chunk_overlap: int):
    return TokenTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)


def print_chunks(label: str, chunks: list[str]):
    print(f"\n{label}")
    print("-" * 80)
    for i, chunk in enumerate(chunks, 1):
        corrupted = " [CORRUPTED]" if "�" in chunk else ""
        print(f"{i:>2}: ({len(chunk)} chars){corrupted} {chunk!r}")
    print(f"\ncontains '�': {any('�' in c for c in chunks)}")


def main():
    chunk_size = 25
    chunk_overlap = 0

    before_splitter = legacy_token_splitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    after_splitter = token_splitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)

    before_chunks = before_splitter.split_text(TEXT)
    after_chunks = after_splitter.split_text(TEXT)

    print("\n" + "=" * 80)
    print("デモ4：日本語テキストの修正前/修正後比較（Token分割の文字化け）")
    print("=" * 80)
    print(f"\ninput text ({len(TEXT)} chars):")
    print(TEXT)
    print(f"chunk_size={chunk_size}, chunk_overlap={chunk_overlap}")

    print_chunks("[Before] TokenTextSplitter (legacy)", before_chunks)
    print_chunks("[After ] token_splitter() in src/splitters.py", after_chunks)


if __name__ == "__main__":
    main()
