---
name: coding-standards
description: Python/TypeScript のコーディング基準とベストプラクティス。コード作成、レビュー、リファクタリング時に適用。
allowed-tools: Read, Grep, Glob
---

# Coding Standards

## Python

### スタイル
- フォーマッタ: ruff (line-length=88)
- インポート順序: stdlib > third-party > local (isort互換)
- 文字列: ダブルクォート優先
- f-string: 変数埋め込みに使用

### 型アノテーション
- 関数シグネチャには型アノテーションを付ける
- `X | None` を使用 (`Optional[X]` より, Python 3.10+)
- `dict`, `list`, `tuple` を使用 (大文字版より, Python 3.9+)
- 複雑な型は `TypeAlias` で命名

### エラーハンドリング
- 裸の `except:` 禁止 → 具体的な例外を指定
- `except Exception as e:` でログ出力を含める
- リトライは `tenacity` を使用

### ロギング
- loguru の `logger.bind(user_name=xxx)` パターン
- レベル: debug(開発), info(通常), warning(回復可能), error(要対応)
- 構造化ログ: `message=key_event...param1=value1`

### FastAPI
- エンドポイントは `async def` で定義
- リクエスト/レスポンスは Pydantic モデル
- バリデーションは `Field` で制約指定

## TypeScript / React

### スタイル
- セミコロン: あり
- インデント: 2スペース
- コンポーネント: 関数コンポーネント + hooks

### 型
- `any` 禁止 → `unknown` + 型ガードで絞り込み
- Props は interface で定義
- API レスポンスは型定義 + バリデーション

### 状態管理
- ローカル状態: `useState`
- 派生状態: `useMemo`
- 副作用: `useEffect` (依存配列を正確に)

## Bad vs Good

```python
# Bad
def process(data):
    try:
        result = do_something(data)
    except:
        pass

# Good
def process(data: dict) -> Result | None:
    try:
        result = do_something(data)
    except ValueError as e:
        logger.error(f"Invalid data: {e}")
        return None
```
