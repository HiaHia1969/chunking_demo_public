from langchain_community.vectorstores import FAISS


def build_faiss(chunks: list[str], embeddings) -> FAISS:
    return FAISS.from_texts(chunks, embedding=embeddings)


def topk_texts(vs: FAISS, query: str, k: int = 3) -> list[str]:
    docs = vs.similarity_search(query, k=k)
    return [d.page_content for d in docs]


def show(title: str, texts: list[str]) -> None:
    print(f"\n===== {title} =====")
    for i, t in enumerate(texts, 1):
        print(f"\n--- top{i} ---\n{t}")
