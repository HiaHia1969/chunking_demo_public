# RAG Chunking Strategy Demo 🚀

[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/)
[![uv](https://img.shields.io/badge/uv-package%20manager-purple.svg)](https://github.com/astral-sh/uv)
[![LangChain](https://img.shields.io/badge/LangChain-latest-green.svg)](https://github.com/langchain-ai/langchain)

RAG（Retrieval-Augmented Generation）システムにおける**チャンキング戦略の違い**が検索精度に与える影響を実証する4つのデモンストレーションです。

## 📋 目次

- [概要](#概要)
- [デモ内容](#デモ内容)
- [前提条件](#前提条件)
- [セットアップ](#セットアップ)
- [使い方](#使い方)
- [プロジェクト構成](#プロジェクト構成)
- [詳細ドキュメント](#詳細ドキュメント)
- [トラブルシューティング](#トラブルシューティング)
- [ライセンス](#ライセンス)

---

## 概要

RAGシステムの検索精度は、**どのようにテキストをチャンク（断片）に分割するか**に大きく依存します。

このリポジトリでは、以下の3つの観点からチャンキング戦略を比較検証します：

1. **overlap（重複）の有無** - 境界での情報欠落を防ぐ
2. **分割アルゴリズム** - Token分割 vs Recursive分割
3. **構造認識** - Markdown/HTML構造の活用

### 🎯 こんな人におすすめ

- RAGシステムを構築している・検討している
- チャンキング戦略の選択に迷っている
- 検索精度の向上方法を知りたい
- LangChainのText Splittersの使い方を学びたい

---

## デモ内容

### 📊 デモ1: overlapの有無で『例外条件が落ちる』を再現

仕様書などで基本ルールと例外ルールが離れて記載されている場合、chunk境界で情報が分断され、重要な例外条件が検索結果から漏れるリスクを実証します。

**学べること**:

- overlapの重要性
- chunk_sizeとoverlapのバランス
- 境界での情報欠落の防止方法

### 📊 デモ2: 固定長（token） vs 再帰分割で『読みやすいチャンク』を比較

Token分割とRecursive分割の違いを可視化し、「読みやすいチャンク = 検索しやすいチャンク」であることを実証します。

**学べること**:

- Token分割の問題点（文の途中で切断）
- Recursive分割の利点（自然な区切り）
- RAGに適した分割方式の選択

### 📊 デモ3: 構造認識（レイアウト解析）に寄せると何が嬉しいか

Markdown/HTMLの構造情報を活用したチャンキングの優位性を実証し、メタデータの価値を理解します。

**学べること**:

- 構造化文書の適切な分割方法
- メタデータ（階層情報）の活用
- トピック単位での完結性の確保

### 📊 デモ4: 日本語テキストの修正前/修正後比較（文字化け再現）

`TokenTextSplitter` の旧実装（修正前）と、現在の `token_splitter()`（修正後）を同条件で比較し、マルチバイト文字の破損有無を確認します。

**学べること**:

- 旧実装で `�` が出る再現
- 修正後に `�` が消える確認
- 「トークン長制御」と「Unicode安全性」の両立

---

## 前提条件

- **Python**: 3.13以上
- **パッケージマネージャー**: [uv](https://github.com/astral-sh/uv)
- **Google Cloud**: Vertex AI APIキー（Gemini Embeddingsを使用）

### Google Cloud APIキーの取得

1. [Google AI Studio](https://aistudio.google.com/app/apikey)にアクセス
2. APIキーを作成
3. プロジェクトIDとリージョンを確認

---

## セットアップ

### 1. リポジトリのクローン

```bash
git clone https://github.com/your-username/chunking_demo.git
cd chunking_demo
```

### 2. uvのインストール（未インストールの場合）

**macOS/Linux**:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows**:

```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 3. 依存パッケージのインストール

```bash
uv sync
```

### 4. 環境変数の設定

プロジェクトルートに`.env`ファイルを作成し、以下を設定します：

```bash
# Google Cloud設定
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_API_KEY=your-api-key

# Embedding設定
GOOGLE_GENAI_USE_VERTEXAI=true
EMBEDDING_MODEL=gemini-embedding-001
```

**設定例**:

```bash
GOOGLE_CLOUD_PROJECT=my-rag-project
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
GOOGLE_GENAI_USE_VERTEXAI=true
EMBEDDING_MODEL=gemini-embedding-001
```

> **注意**: `.env`ファイルは`.gitignore`に含まれており、Gitにコミットされません。

---

## 使い方

### すべてのデモを順番に実行

```bash
# デモ1: overlapの効果
uv run python -m demos.demo1_overlap_effect

# デモ2: Token vs Recursive分割
uv run python -m demos.demo2_token_vs_recursive

# デモ3: 構造認識（レイアウト解析）
uv run python -m demos.demo3_semantic_breakpoints

# デモ4: 日本語文字化けの修正前/修正後比較
uv run python -m demos.demo4_unicode_before_after
```

### 個別デモの実行

#### デモ1: overlapの効果検証

```bash
uv run python -m demos.demo1_overlap_effect
```

**出力例**:

```
================================================================================
デモ1：overlapの有無で『例外条件が落ちる』を再現
================================================================================

【パターン1】overlap=0 の場合: 3個のチャンクに分割
...

【結果1】overlap=0の場合 (Top1のみ)
判定: × 例外設定(X=OFF)が欠落！重要な情報が取得できていない

【結果2】overlap=70の場合 (Top1のみ)
判定: × 例外設定(X=OFF)が欠落！重要な情報が取得できていない

【参考】Top2まで取得した場合の比較
overlap=0:   Top2で例外設定を取得: ○
overlap=70: Top2で例外設定を取得: ○
```

#### デモ2: 分割方式の比較

```bash
uv run python -m demos.demo2_token_vs_recursive
```

**出力例**:

```
【パターン1】Token分割 (chunk_size=25トークン)
結果: 7個のチャンクに分割

チャンク1 (23文字) [NG] 文の途中で切断:
『RAGのチャンキングは単なる分割ではありませ』

【パターン2】Recursive分割 (chunk_size=120文字)
結果: 1個のチャンクに分割

チャンク1 (104文字) [OK] 自然な区切り:
『RAGのチャンキングは単なる分割ではありません。...』
```

#### デモ3: 構造認識の活用

```bash
uv run python -m demos.demo3_semantic_breakpoints
```

**出力例**:

```
【パターン2】Markdown構造を活用（Header認識分割）

Chunk 1
メタデータ: {'Header 1': 'システム設定ガイド', 'Header 2': '1. A部品の設定', ...}
内容: A部品の設定方針は次の通りです。...
```

---

## プロジェクト構成

```
chunking_demo/
├── README.md              # このファイル
├── pyproject.toml         # プロジェクト設定・依存関係
├── .env                   # 環境変数（要作成、gitignoreに含む）
├── .python-version        # Python バージョン指定
│
├── demos/                 # デモスクリプト
│   ├── __init__.py
│   ├── demo1_overlap_effect.py           # デモ1: overlap効果
│   ├── demo2_token_vs_recursive.py       # デモ2: 分割方式比較
│   ├── demo3_semantic_breakpoints.py     # デモ3: 構造認識
│   └── demo4_unicode_before_after.py     # デモ4: 修正前/修正後比較
│
├── src/                   # コアモジュール
│   ├── __init__.py
│   ├── config.py          # 環境変数読み込み
│   ├── embeddings.py      # Embeddings取得
│   ├── splitters.py       # テキスト分割機能
│   └── vectorstore.py     # FAISSベクトルストア
│
└── docs/                  # ドキュメント
    ├── demo-guide.md      # 詳細ガイド（ブログ記事レベル）
    └── unicode-token-splitting.md # 日本語でのToken分割文字化け対策
```

---

## 詳細ドキュメント

各デモの詳細な解説、ベストプラクティス、実装例などは以下をご覧ください：

📖 **[デモ詳細ガイド](docs/demo-guide.md)** - ブログ記事レベルの包括的な解説
📖 **[Unicode文字化け対策ノート](docs/unicode-token-splitting.md)** - 日本語テキスト分割時の注意点と修正方法

### 主な内容

- 各デモの背景と目的
- 実行結果の詳細解説
- ベストプラクティス
- ユースケース別推奨設定
- 実装コード例
- よくある失敗パターン
- チェックリスト

---

## トラブルシューティング

### ❌ `ImportError: Could not import tiktoken`

**原因**: tiktokenパッケージが不足

**解決策**:

```bash
uv add tiktoken
```

### ❌ `UnicodeEncodeError: 'cp932' codec can't encode character`

**原因**: Windowsターミナルの文字エンコーディング問題

**解決策**:

```powershell
# PowerShellで以下を実行
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
```

または、UTF-8対応のターミナル（Windows Terminal、Git Bash）を使用してください。

### ❌ `API Key authentication failed`

**原因**: 環境変数が正しく設定されていない

**解決策**:

1. `.env`ファイルが存在するか確認
2. `GOOGLE_API_KEY`が正しく設定されているか確認
3. APIキーが有効か[Google AI Studio](https://aistudio.google.com/app/apikey)で確認

### ❌ `TimeoutError` during execution

**原因**: API呼び出しのタイムアウト

**解決策**:

- インターネット接続を確認
- 少し時間をおいて再実行
- Google Cloud APIの状態を確認

---

## 技術スタック

- **Python**: 3.13
- **パッケージマネージャー**: [uv](https://github.com/astral-sh/uv)
- **LLM Framework**: [LangChain](https://github.com/langchain-ai/langchain)
- **Embeddings**: Google Generative AI Embeddings (Vertex AI)
- **Vector Store**: [FAISS](https://github.com/facebookresearch/faiss)
- **Linter/Formatter**: [Ruff](https://github.com/astral-sh/ruff)

### 主要な依存パッケージ

- `langchain` - LLMアプリケーション構築フレームワーク
- `langchain-google-genai` - Google Gemini統合
- `langchain-community` - コミュニティ提供のコンポーネント
- `faiss-cpu` - ベクトル類似度検索
- `tiktoken` - Token分割用
- `python-dotenv` - 環境変数管理

---

## 参考リソース

### 公式ドキュメント

- [LangChain Text Splitters](https://python.langchain.com/docs/modules/data_connection/document_transformers/)
- [Google Vertex AI Embeddings](https://github.com/langchain-ai/langchain-google/discussions/1422)
- [FAISS Wiki](https://github.com/facebookresearch/faiss/wiki)

### 関連記事

- [OpenAI Embeddings Best Practices](https://platform.openai.com/docs/guides/embeddings/use-cases)
- [RAG Chunking Strategies](https://www.pinecone.io/learn/chunking-strategies/)

---

## コントリビューション

バグ報告、機能リクエスト、プルリクエストを歓迎します！

1. このリポジトリをフォーク
2. フィーチャーブランチを作成 (`git checkout -b feature/amazing-feature`)
3. 変更をコミット (`git commit -m 'Add some amazing feature'`)
4. ブランチにプッシュ (`git push origin feature/amazing-feature`)
5. プルリクエストを作成

---

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。詳細は[LICENSE](LICENSE)ファイルをご覧ください。

---

## 作者

**Aoi Noguchi**

プロジェクトリンク: [https://github.com/HiaHia1969/chunking_demo](https://github.com/HiaHia1969/chunking_demo)

---

## 謝辞

- [LangChain](https://github.com/langchain-ai/langchain) - 素晴らしいLLMフレームワーク
- [uv](https://github.com/astral-sh/uv) - 高速なPythonパッケージマネージャー
- [Google Gemini](https://ai.google.dev/) - 高性能なEmbeddingsモデル

---

**Happy Chunking! 🚀**
