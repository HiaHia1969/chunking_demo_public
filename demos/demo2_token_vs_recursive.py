from src.splitters import recursive_splitter, token_splitter

TEXT = """
RAGのチャンキングは単なる分割ではありません。
検索精度と文脈保持、さらにコストとレイテンシのトレードオフを制御する設計判断です。
例えば、条件・例外・参照が多い仕様書では、文脈の断片化が致命的になります。
"""


def main():
    print("\n" + "="*80)
    print("デモ2：固定長（token） vs 再帰分割で『読みやすいチャンク』を比較")
    print("="*80)
    print("\n【比較のポイント】")
    print("Token分割: 機械的に固定長で切る → 文の途中でも容赦なく切断")
    print("Recursive分割: 自然な区切り（改行・句点）を優先 → 意味的まとまりを保持")
    print("="*80)
    print(f"\n元のテキスト ({len(TEXT)}文字):")
    print(TEXT)
    print("="*80)

    token_split = token_splitter(chunk_size=25, chunk_overlap=0)
    rec_split = recursive_splitter(chunk_size=120, chunk_overlap=0)

    token_chunks = token_split.split_text(TEXT)
    rec_chunks = rec_split.split_text(TEXT)

    print("\n【パターン1】Token分割 (chunk_size=25トークン)")
    print(f"結果: {len(token_chunks)}個のチャンクに分割")
    print("-" * 80)
    for i, c in enumerate(token_chunks, 1):
        # 文の途中で切れているかチェック
        is_broken = not (c.strip().endswith(('。', '、', '\n')) or i == len(token_chunks))
        marker = " [NG] 文の途中で切断" if is_broken else ""
        print(f"\nチャンク{i} ({len(c)}文字){marker}:")
        print(f"『{c}』")

    print("\n" + "="*80)
    print("\n【パターン2】Recursive分割 (chunk_size=120文字)")
    print(f"結果: {len(rec_chunks)}個のチャンクに分割")
    print("-" * 80)
    for i, c in enumerate(rec_chunks, 1):
        # 自然な区切りかチェック
        is_natural = c.strip().endswith(('。', '\n')) or i == len(rec_chunks)
        marker = " [OK] 自然な区切り" if is_natural else ""
        print(f"\nチャンク{i} ({len(c)}文字){marker}:")
        print(f"『{c}』")

    print("\n" + "="*80)
    print("【読みやすさの評価】")
    print("-" * 80)
    print("Token分割:")
    print("  × 文の途中で切れており、意味が分断されている")
    print("  × 人間が読んでも、検索エンジンが解釈しても不自然")
    print("\nRecursive分割:")
    print("  ○ 文や段落の区切りで分割され、意味のまとまりが保たれている")
    print("  ○ 検索時に文脈が理解しやすく、精度向上に貢献")
    print("\n【結論】")
    print("RAGでは『読みやすいチャンク = 検索しやすいチャンク』。")
    print("Recursive分割は自然な区切りを優先するため、意味的な検索精度が向上する。")
    print("="*80)


if __name__ == "__main__":
    main()
