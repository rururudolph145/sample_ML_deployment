---
name: test
description: テストの生成・実行。既存コードに対するユニットテストを作成しpytestで実行。
allowed-tools: Read, Glob, Grep, Bash, Edit, Write
---

# Test Generator & Runner

テストの作成または実行を行います。

## モード判定

- 引数が `run` → 既存テストを実行
- 引数がファイルパス → そのファイルのテストを生成
- 引数なし → 変更されたファイルのテストを実行

## テスト生成ルール

1. **テストファイルの配置**: `tests/` ディレクトリに `test_<module>.py` として作成
2. **フレームワーク**: pytest を使用
3. **カバレッジ対象**:
   - 正常系: 主要な入出力パターン
   - 異常系: 不正入力、例外ケース
   - 境界値: 空、最大値、None
4. **モック**: 外部API呼び出しは `unittest.mock` でモック化
5. **命名**: `test_<関数名>_<条件>` の形式

## テスト実行

```bash
# 全テスト
python -m pytest tests/ -v

# 特定ファイル
python -m pytest tests/test_xxx.py -v

# カバレッジ付き
python -m pytest tests/ --cov=. --cov-report=term-missing
```

対象: $ARGUMENTS
