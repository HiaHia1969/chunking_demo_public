from langchain_text_splitters import (
    CharacterTextSplitter,
    HTMLHeaderTextSplitter,
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)


def token_splitter(chunk_size: int, chunk_overlap: int):
    # TokenTextSplitter can split multibyte chars mid-sequence and corrupt text.
    # This keeps token-aware sizing while preserving valid Unicode boundaries.
    return CharacterTextSplitter.from_tiktoken_encoder(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separator="",
        keep_separator=False,
    )


def recursive_splitter(chunk_size: int, chunk_overlap: int, separators=None):
    if separators is None:
        return RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=separators,
    )


def markdown_header_splitter(headers_to_split_on):
    return MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)


def html_header_splitter(headers_to_split_on):
    return HTMLHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
