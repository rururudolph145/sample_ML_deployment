---
name: tdd
description: テスト駆動開発ワークフロー。RED→GREEN→REFACTORのサイクルで実装。
allowed-tools: Read, Glob, Grep, Bash, Edit, Write
---

# TDD Workflow

テスト駆動開発で $ARGUMENTS を実装してください。

## 手順

### 1. インターフェース定義
- 対象の関数/クラスのシグネチャを定義
- 入出力の型を明確にする

### 2. RED (失敗するテストを書く)
- `tests/test_<module>.py` にテストを作成
- 正常系、異常系、境界値のテストケースを書く
- `python -m pytest tests/test_<module>.py -v` で失敗を確認

### 3. GREEN (テストを通す最小限の実装)
- テストが通る最小限のコードを実装
- 再度テストを実行して全て通ることを確認

### 4. REFACTOR (リファクタリング)
- テストが通ったままコードを改善
- 命名、構造、重複の排除
- `ruff check` で品質チェック

### 5. カバレッジ確認
```bash
python -m pytest tests/test_<module>.py --cov=. --cov-report=term-missing -v
```

各ステップの進捗を報告してください。

対象: $ARGUMENTS
