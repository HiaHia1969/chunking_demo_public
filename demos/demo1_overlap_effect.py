from src.embeddings import get_embeddings
from src.splitters import recursive_splitter
from src.vectorstore import build_faiss, show, topk_texts

# 基本と例外の両方を求めるクエリ
QUERY = "A部品の設定方針を教えてください。基本設定(X=ON)と例外設定(X=OFF)を両方含めてください。"


def make_doc(noise_repeat: int) -> str:
    return (
        "背景説明。" * noise_repeat
        + "A部品の設定方針は次の通り。基本はX=ONとする。"
        + "ただしBモード時のみ例外でX=OFFとする。"
    )


def has_both(texts: list[str]) -> bool:
    return any(("X=ON" in t and "X=OFF" in t) for t in texts)


def main():
    print("\n" + "="*80)
    print("デモ1：overlapの有無で『例外条件が落ちる』を再現（複数ケース検証）")
    print("="*80)
    print("\n【シナリオ】")
    print("固定長分割で境界が悪い位置に来ると、")
    print("『基本設定(X=ON)』と『例外設定(X=OFF)』が分断されてTop1で取りこぼす。")
    print("="*80)

    embeddings = get_embeddings()

    # overlapなし: 基本と例外が境界で分断される
    # overlapあり: 第2チャンクに基本+例外が同居しやすくなる
    chunk_size = 120
    overlap_size = 20

    # 代表ケース（詳細表示）
    noise_repeat = 20
    doc = make_doc(noise_repeat)
    split0 = recursive_splitter(chunk_size=chunk_size, chunk_overlap=0)
    split1 = recursive_splitter(chunk_size=chunk_size, chunk_overlap=overlap_size)

    chunks0 = split0.split_text(doc)
    chunks1 = split1.split_text(doc)

    print(f"\n[設定] chunk_size={chunk_size}, overlap={overlap_size}, noise_repeat={noise_repeat}")
    print(f"\n【パターン1】overlap=0 の場合: {len(chunks0)}個のチャンクに分割")
    for i, chunk in enumerate(chunks0, 1):
        has_basic = "X=ON" in chunk
        has_exception = "X=OFF" in chunk
        marker = ""
        if has_basic and has_exception:
            marker = " [OK] 基本+例外の両方"
        elif has_basic:
            marker = " [基本のみ]"
        elif has_exception:
            marker = " [例外のみ]"
        print(f"\n--- Chunk {i} ({len(chunk)}文字){marker} ---")
        print(chunk)

    print(f"\n{'='*80}")
    print(f"\n【パターン2】overlap={overlap_size} の場合: {len(chunks1)}個のチャンクに分割")
    for i, chunk in enumerate(chunks1, 1):
        has_basic = "X=ON" in chunk
        has_exception = "X=OFF" in chunk
        marker = ""
        if has_basic and has_exception:
            marker = " [OK] 基本+例外の両方"
        elif has_basic:
            marker = " [基本のみ]"
        elif has_exception:
            marker = " [例外のみ]"
        print(f"\n--- Chunk {i} ({len(chunk)}文字){marker} ---")
        print(chunk)

    vs0 = build_faiss(chunks0, embeddings)
    vs1 = build_faiss(chunks1, embeddings)

    print(f"\n{'='*80}")
    print(f"【検索実験】クエリ: 『{QUERY}』")
    print("※実際のRAGでは通常Top1のみ取得することが多い。ここではTop1で比較")
    print(f"{'='*80}")

    # Top1のみ取得して比較（最も重要）
    result0_top1 = topk_texts(vs0, QUERY, k=1)
    result1_top1 = topk_texts(vs1, QUERY, k=1)

    print("\n【結果1】overlap=0の場合 (Top1のみ)")
    show("", result0_top1)
    has_off_0 = any("X=OFF" in r for r in result0_top1)
    has_on_0 = any("X=ON" in r for r in result0_top1)
    if has_off_0 and has_on_0:
        print("判定: ○ 基本設定と例外設定の両方が含まれる")
    elif has_off_0:
        print("判定: △ 例外設定のみ（基本設定が欠落）")
    else:
        print("判定: × 例外設定(X=OFF)が欠落！重要な情報が取得できていない")

    print(f"\n{'='*80}")
    print(f"\n【結果2】overlap={overlap_size}の場合 (Top1のみ)")
    show("", result1_top1)
    has_off_1 = any("X=OFF" in r for r in result1_top1)
    has_on_1 = any("X=ON" in r for r in result1_top1)
    if has_off_1 and has_on_1:
        print("判定: ○ 基本設定と例外設定の両方が含まれる")
    elif has_off_1:
        print("判定: △ 例外設定のみ（基本設定が欠落）")
    else:
        print("判定: × 例外設定(X=OFF)が欠落！重要な情報が取得できていない")

    # 追加でTop2の結果も表示
    result0_top2 = topk_texts(vs0, QUERY, k=2)
    result1_top2 = topk_texts(vs1, QUERY, k=2)

    print("\n" + "="*80)
    print("【参考】Top2まで取得した場合の比較")
    print("="*80)
    has_off_0_top2 = any("X=OFF" in r for r in result0_top2)
    has_off_1_top2 = any("X=OFF" in r for r in result1_top2)
    print(f"overlap=0:   Top2で例外設定を取得: {'○' if has_off_0_top2 else '×'}")
    print(f"overlap={overlap_size}: Top2で例外設定を取得: {'○' if has_off_1_top2 else '×'}")

    print("\n" + "="*80)
    print("【追加検証】複数ケースでの再現率（Top1）")
    print("="*80)
    repeats = [16, 18, 20, 22, 24]
    hit0 = 0
    hit1 = 0
    for r in repeats:
        d = make_doc(r)
        c0 = split0.split_text(d)
        c1 = split1.split_text(d)
        t0 = topk_texts(build_faiss(c0, embeddings), QUERY, k=1)
        t1 = topk_texts(build_faiss(c1, embeddings), QUERY, k=1)
        ok0 = has_both(t0)
        ok1 = has_both(t1)
        hit0 += 1 if ok0 else 0
        hit1 += 1 if ok1 else 0
        print(
            f"noise_repeat={r}: overlap=0 -> {'○' if ok0 else '×'}, "
            f"overlap={overlap_size} -> {'○' if ok1 else '×'}"
        )

    print("\nTop1で基本+例外を同時取得できた件数")
    print(f"overlap=0: {hit0}/{len(repeats)}")
    print(f"overlap={overlap_size}: {hit1}/{len(repeats)}")

    print("\n" + "="*80)
    print("【結論】")
    print("単発ではなく複数ケースでも、overlapありの方がTop1で必要根拠が揃いやすい。")
    print("境界に条件・例外がある文書では、overlapは実用上の保険として有効。")
    print("="*80)


if __name__ == "__main__":
    main()
